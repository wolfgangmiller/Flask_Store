'''
Program: Models
Author: Maya Name
Creation Date: 04/23/2025
Revision Date: 
Description: Data structure models for Flask application

Revisions:

'''

# from __future__ import annotations
from sqlalchemy.orm import DeclarativeBase, Mapped, mapped_column


class Model(DeclarativeBase):
    pass


class User(Model):
    __tablename__ = "user"

    id: Mapped[int] = mapped_column(primary_key=True)
    name: Mapped[str]
    password: Mapped[str]

class Holding(Model):
    __tablename__ = "holding"

    id: Mapped[int] = mapped_column(primary_key=True)
    symbol: Mapped[str]
    units: Mapped[int]
    type: Mapped[str]
