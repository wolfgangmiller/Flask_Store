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


class Base(DeclarativeBase):
    pass


class User(Base):
    __tablename__ = "user"

    id: Mapped[int] = mapped_column(primary_key=True)
    name: Mapped[str]
    password: Mapped[str]

class Holding(Base):
    __tablename__ = "holding"

    id: Mapped[int] = mapped_column(primary_key=True)
    symbol: Mapped[str]
    units: Mapped[int]
    type: Mapped[str]
