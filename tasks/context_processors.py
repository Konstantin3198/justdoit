from django.http import HttpRequest

def nav_options(request:HttpRequest):
    return {
        'nav_options':[
            {
                'name':'All Tasks',
                'value':'all',
                'static_url':'tasks/images/today.svg',
                'url':'/dashboard/tasks/'
            },{
                'name':'Important',
                'value':'important',
                'static_url':'tasks/images/important.svg',
                'url':'/dashboard/tasks/?category=important'
            },{
                'name':'Home',
                'value':'home',
                'static_url':'tasks/images/home.svg',
                'url':'/dashboard/tasks/?category=home'
            },{
                'name':'Personal',
                'value':'personal',
                'static_url':'tasks/images/personal.svg',
                'url':'/dashboard/tasks/?category=personal'
            },{
                'name':'Work',
                'value':'work',
                'static_url':'tasks/images/work.svg',
                'url':'/dashboard/tasks/?category=work'
            }
        ]
    }