"""
Program: __init__
Author: Maya Name
Creation Date: 04/23/2025
Revision Date: 
Description: Initialization file for Flask application

"""

from flask import Flask
from .extensions import db
from .routes import pages

def create_app():
    app = Flask(__name__)
    app.config |= {
        "SQLALCHEMY_ENGINES": {
            "default": "sqlite:///app.sqlite",
        },
    }
    # app.config.from_prefixed_env()
    db.init_app(app)

    app.register_blueprint(pages)

    return app