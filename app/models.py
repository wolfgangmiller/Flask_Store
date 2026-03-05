'''
Program: Models
Author: Maya Name
Creation Date: 04/23/2025
Revision Date: 
Description: Data structure models for Flask application

Revisions:

'''

from __future__ import annotations
from datetime import date, datetime, timezone
from decimal import Decimal
from sqlalchemy import (Date, 
                        DateTime, 
                        ForeignKey, 
                        Integer, 
                        Numeric,                       
                        String, 
                        Text)
from sqlalchemy.orm import Mapped, mapped_column, relationship
from sqlalchemy.orm import DeclarativeBase, Mapped, mapped_column
from werkzeug.security import (generate_password_hash, 
                               check_password_hash)

class Base(DeclarativeBase):
    pass


class Department(Base):
    __tablename__ = 'department'

    dept_id: Mapped[int] = mapped_column(primary_key=True)
    dept_name: Mapped[str] = mapped_column(String(25), nullable=False)

    # Relationship to Employee (one-to-many)
    employees: Mapped[list[Employee]] = relationship(back_populates='dept')

    def __repr__(self):
        return f'Department: {self.dept_id} {self.dept_name}'  


class Employee(Base):
    __tablename__ = "employee"

    employee_id: Mapped[int] = mapped_column(primary_key=True)
    first_name: Mapped[str] = mapped_column(String(50), nullable=False)
    last_name: Mapped[str] = mapped_column(String(50), nullable=False)
    title_id: Mapped[int] = mapped_column(Integer, 
                    ForeignKey('emp_title.title_id'),
                    nullable=False )
    dept_id: Mapped[int] = mapped_column(Integer, 
                    ForeignKey('department.dept_id'),
                    nullable=False )
    reports_to_id: Mapped[int | None] = mapped_column(Integer, 
                           ForeignKey('employee.employee_id'))
    birth_date: Mapped[date] = mapped_column(Date, nullable=False)
    hire_date: Mapped[date] = mapped_column(Date, 
                                    default=date.today,
                                    nullable=False)
    address: Mapped[str] = mapped_column(String(200), nullable=False)
    city: Mapped[str] = mapped_column(String(50), nullable=False)
    state_id: Mapped[int] = mapped_column(Integer, 
                    ForeignKey('state.state_id'),
                    nullable=False)
    postal_code: Mapped[str] = mapped_column(String(20), nullable=False)
    home_phone: Mapped[str] = mapped_column(String(20), nullable=False)
    office_phone: Mapped[str | None] = mapped_column(String(20), nullable=True)
    email: Mapped[str] = mapped_column(String(100), nullable=False, unique=True)
    user_id: Mapped[int | None] = mapped_column(Integer, 
                    ForeignKey('user.user_id'),
                    unique=True,
                    nullable=True)

    # Relationships to title, dept, state, manager, direct_reports, invoices ()
    title: Mapped[EmpTitle] = relationship( back_populates='employees')
    dept: Mapped[Department] = relationship(back_populates='employees')
    state: Mapped[State] = relationship(back_populates='employees')
    manager: Mapped[Employee | None] = relationship(remote_side=[employee_id], 
                                                    back_populates='direct_reports')
    direct_reports: Mapped[list[Employee]] = relationship( back_populates='manager')

    #Relationship to User (one-to-one)
    user: Mapped[User] = relationship(
        back_populates="employee", 
        uselist=False,
        foreign_keys=[user_id]  
    )

    def __repr__(self):
        return f'Employee: {self.employee_id} {self.first_name} {self.last_name} {self.title})'
    


class EmpTitle(Base):
    __tablename__ = 'emp_title'

    title_id: Mapped[int] = mapped_column(primary_key=True)
    title_name: Mapped[str] = mapped_column(String(30), nullable=False)

    # Relationship to Employee (one-to-many)
    employees: Mapped[list[Employee]] = relationship(back_populates='title')

    def __repr__(self):
        return f'Emp Title: {self.title_id} {self.title_name}'


class State(Base):
    __tablename__ = 'state'

    state_id: Mapped[int] = mapped_column(primary_key=True)
    state_name: Mapped[str] = mapped_column(String(50), nullable=False)
    state_code: Mapped[str] = mapped_column(String(2), nullable=False)

    employees: Mapped[list[Employee]] = relationship(back_populates='state')


    def __repr__(self):
        return f'State: {self.state_id} {self.state_name}'  


class User(Base):
    __tablename__ = "user"

    user_id: Mapped[int] = mapped_column(primary_key=True)
    username: Mapped[str] = mapped_column(String(50), nullable=False)
    password: Mapped[str] = mapped_column(String(200), nullable=False)
    created_at: Mapped[datetime] = mapped_column(DateTime, 
                                                 default=lambda: datetime.now(timezone.utc),
                                                 onupdate=lambda: datetime.now(timezone.utc),
                                                 nullable=False)
    last_login: Mapped[datetime | None] = mapped_column(DateTime, 
                                                 onupdate=lambda: datetime.now(timezone.utc),
                                                 nullable=True)

    def set_password(self, password):
        self.password = generate_password_hash(password)

    def check_password(self, password):
        return check_password_hash(self.password, password)
    
    def get_id(self):
            """ Override get_id to return user_id as string for 
                Flask-Login compatibility
            """
            return str(self.user_id)

    # Relationship to Employee (One-to-one)
    employee: Mapped[Employee] = relationship(
        back_populates="user")

    def __repr__(self):
        return f'User: {self.user_id} {self.username} (Employee ID: {self.employee_id})'

