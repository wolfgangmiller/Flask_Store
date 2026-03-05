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
from sqlalchemy.orm import aliased
from app.extensions import db
from app.models import Department, Employee, EmpTitle, User


pages = Blueprint('pages', __name__)

@pages.route('/')
@pages.route('/index')
def index():
    head_title = 'Home'
    page_title = 'Employee Directory'

    # Pagination setup
    page = request.args.get('page', 1, type=int)
    per_page = 5
    offset = (page - 1) * per_page
    total_employees = db.session.scalar(select(func.count())
                                       .select_from(Employee))
    total_pages = (total_employees + per_page - 1) // per_page

    # Aliases for self-join
    m = aliased(Employee)

    # Query to get employees with their department and manager
    stmt = (
    select(
        Employee.first_name,
        Employee.last_name,
        User.username,
        EmpTitle.title_name,
        m.last_name.label("Manager"),
        Department.dept_name)
    .join(Department, Employee.dept_id == Department.dept_id)
    .join(EmpTitle, Employee.title_id == EmpTitle.title_id)
    .join(User, Employee.user_id == User.user_id)
    .outerjoin(m, Employee.reports_to_id == m.employee_id)
    .order_by(Employee.last_name))

    results = db.session.execute(stmt.offset(offset).limit(per_page))
    employees = results.mappings().all()

    return render_template('index.html',
                           head_title=head_title,
                           page_title=page_title,
                           employees=employees,
                           page=page,
                           total_pages=total_pages)