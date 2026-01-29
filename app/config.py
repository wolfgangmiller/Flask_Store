"""
Program: Config
Author: Maya Name
Creation Date: 04/23/2025
Revision Date: 
Description: Configuration file for Flask application

Revisions:

"""

import os
from dotenv import load_dotenv
from pathlib import Path

basedir = Path(__file__).resolve().parent
load_dotenv(basedir / '.env')


class Config:
    SECRET_KEY = os.getenv('SECRET_KEY') 
    SQLALCHEMY_ENGINES = {
        "default": os.environ.get('SQLALCHEMY_DATABASE_URI')
    }

    


