# JustDoIt

## Description

This is an advanced Todo app embedded with a reliable authentication system and account edit options,
in order to offer to it's users customizable experience!
Note: User's timezone is adjusted automatically!

## Main Prerequisites

Django >= 6.1.3
django-storages >= 1.14.6
django-tailwind-cli >= =4.8.2
pillow >= 13.0.0
psycopg2-binary >= 2.9.13

You can see the requirements.txt file for the entire list.

## Installation

1. Clone the repository:
   ```bash
   git clone https://github.com](https://github.com/Konstantin3198/justdoit.git
   ```
2. Navigate to the project directory:
   ```bash
   cd justdoit
   ```
3. Create a virtual environment(Recommended):
   ```bash
   python -m venv .venv
   ```
4. Activate the virtual environemt:
   ```bash
   source .venv/bin/activate
   ```
5. Install all the requirements:
   ```bash
   python -m pip install -r requirements.txt
   ```
6. Populate the database:
   
   Note: If you don't have installed postgreSQL in you're machine or available in Docker. You should change the default database in you're settings.py file
   to DATABASES = {'default': {'ENGINE':'django.db.backends.sqlite3,'NAME': BASE_DIR / 'db.sqlite3'}}, unless you'll get an error.
   If you do just define an .env file with your own NAME, USER and PASSWORD. 
   ```bash
   python manage.py migrate
   ```
7. Run the project's server:
   ```bash
   python manage.py tailwind runserver
   ```
   
### You are Ready!
   

