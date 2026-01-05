
"""
Program: App
Author: Maya Name
Creation Date: 04/23/2025
Revision Date: 
Description: File that launches the Flask application

Revisions:

"""

from app import create_app

app = create_app()

if __name__ == '__main__':
    app.run()