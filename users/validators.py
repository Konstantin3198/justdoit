from django.core import validators
from django.core.exceptions import ValidationError
from django.contrib.auth import password_validation
from django.core.files.uploadedfile import UploadedFile
from PIL import Image, UnidentifiedImageError
import os

class UserValidator:
  def __init__(self,data:dict):
    self.errors={}
    self.validated_data={}
    self.username=data.get('username','')
    self.email=data.get('email','')
    self.password=data.get('password','')

  def validate_username(self)->None:
    if len(self.username) < 6:
      self.errors['username']="username must be at least 6 characters."
      return
    if len(self.username) > 100:
      self.errors['username']="username must be less than 100 characters"
      return
    self.validated_data['username']=self.username
    return

  def validate_email(self)->None:
    try:
      validators.validate_email(self.email)
    except ValidationError as e:
      self.errors['email']=e.messages[0]
    else:
      self.validated_data['email']=self.email

  def validate_password(self)->None:
    try:
      password_validation.validate_password(
        self.password, 
        [password_validation.MinimumLengthValidator,
        password_validation.NumericPasswordValidator]
      )
    except ValidationError as e:
      self.errors['password']=e.messages[0]
    else:
      self.validated_data['password']=self.password

  def is_valid(self,*,username:bool,email:bool,password:bool):
    if username:
      self.validate_username()
    if email:
      self.validate_email()
    if password:
      self.validate_password()
    if len(self.errors)>0:
      return False
    return True

class FileValidator:
  def __init__(self,file:UploadedFile):
    self.errors={}
    self.mime_types=['image/png','image/jpeg','image/webp','image/svg']
    self.validated_file=None
    self.validated_ext=None
    self.file=file
  
  def validate_file(self):
    self.errors={}
    if self.file.size > 2.5*1024*1024 or self.file.size == 0:
      self.errors['file']="The file must be at most 2.5MB."
      return
    try:
      with Image.open(self.file) as val_file:
        if val_file.get_format_mimetype() not in self.mime_types:
          self.errors['file']="The file must be png, jpg or webp."
          return
        val_file.verify()
        
    except (ValidationError,UnidentifiedImageError,OSError,Image.DecompressionBombError):
      self.errors['file']="Unsupported or unrecognized image file."
    else:
      self.validated_file=self.file
      self.validated_ext=os.path.split(val_file.get_format_mimetype())[1].lower()
    finally:
      if hasattr(self.file,'seek'):
        self.file.seek(0)

  def is_valid(self):
    self.validate_file()
    if len(self.errors)>0:
      return False
    return True
    
      
    
