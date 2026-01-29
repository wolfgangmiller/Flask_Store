"""
Program: __init__
Author: Maya Name
Creation Date: 04/23/2025
Revision Date: 
Description: Initialization file for Flask application

"""

from flask import Flask
from .config import Config
from .extensions import db
from .models import Base, User, Holding
from .routes import pages

def create_app():
    app = Flask(__name__)
    app.config.from_object(Config)

    db.init_app(app)

    with app.app_context():
        Base.metadata.create_all(db.engine)

    app.register_blueprint(pages)

    return app