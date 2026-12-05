from django.utils import timezone
import datetime


class TaskValidator:
   # __slots__=('errors','validated_data','description','category','is_important','starts_at')
    def __init__(self,data:dict):
        self.errors={}
        self.validated_data={}
        self.description=data.get('description','')
        self.category=data.get('category')
        self.is_important=data.get('is_important')
        self.starts_at=data.get('starts_at')
        
    def _validate_description(self,maxlength:int):
        if not(isinstance(self.description,str)):
            self.errors['description']="description must be string."
            return
        self.description=self.description.strip()
        if not(len(self.description)>0 and len(self.description)<=maxlength):
            self.errors['description']=f"description must be less than {maxlength} characters."
            return
        self.validated_data['description']=self.description

    def _validate_category(self):
        categories=['work','personal','home']
        if self.category not in categories:
            self.errors['category']="invalid category."
            return
        self.validated_data['category']=self.category

    def _validate_is_important(self):
        acceptables=['true','1',True,'false','0',False]
        if self.is_important not in acceptables:
            self.errors['is_important']="must be a boolean value."
            return
        elif self.is_important in acceptables[0:3]:
            self.validated_data['is_important']=True
        else: 
            self.validated_data['is_important']=False
    @staticmethod
    def get_utc_offset(current_utc):
        try:
            int_utc=int(current_utc)
        except (ValueError,TypeError):
            return None
        else:
            if int_utc not in range(-12,14):
                return None
            return int_utc
            
    
    def _validate_starts_at(self,current_utc:str):
        try:
           naive_starts_at = datetime.datetime.fromisoformat(self.starts_at)
        except (ValueError,TypeError):
           self.errors['starts_at']='invalid datetime.'
        else:
           utc_integer=TaskValidator.get_utc_offset(current_utc)
           if  utc_integer is None:
               self.errors['starts_at']="invalid utc."
               return
           utc_offset=timezone.timezone(offset=datetime.timedelta(hours=utc_integer))
          
           aware_starts_at=naive_starts_at.replace(tzinfo=utc_offset)
           local_now=timezone.now().replace(tzinfo=utc_offset)
           local_now=local_now+datetime.timedelta(hours=utc_integer)
           print('local time=>',local_now)
           if aware_starts_at <= local_now:
               self.errors['starts_at']="the task must be defined in the future."
               return
           self.validated_data['starts_at']=aware_starts_at
            
    def is_valid(self,current_utc:str):
        self._validate_description(500)
        self._validate_category()
        self._validate_is_important()
        self._validate_starts_at(current_utc)
        if len(self.errors) > 0:
            return False
        return True