"""
Program: Routes
Author: Maya Name
Creation Date: 04/23/2025
Revision Date: 
Description: Routes file for Flask application


Revisions:

"""


from flask import Blueprint, render_template, request
from sqlalchemy import select, func
from app.extensions import db
from app.models import Holding

pages = Blueprint('pages', __name__)

@pages.route('/')
@pages.route('/index')
def index():
    head_title = 'Home'
    page_title = 'SQLAlchemy Lite with Pagination'

    # Pagination setup
    page = request.args.get('page', 1, type=int)
    per_page = 5
    offset = (page - 1) * per_page
    total_holdings = db.session.scalar(select(func.count())
                                       .select_from(Holding))
    total_pages = (total_holdings + per_page - 1) // per_page

    holdings = db.session.scalars(
        select(Holding)
        .order_by(Holding.symbol)
        .limit(per_page)
        .offset(offset)
    ).all() 

    return render_template('index.html',
                           head_title=head_title,
                           page_title=page_title,
                           holdings=holdings,
                           page=page,
                           total_pages=total_pages)