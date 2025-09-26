from sqlalchemy import (
    Column,
    Integer,
    String,
    DateTime,
    func,
)

from app import db
from sqlalchemy.ext.declarative import declarative_base

Base: declarative_base = db.Model


class Role(Base):
    __tablename__ = "roles"
    id = Column(Integer, primary_key=True)
    role_name = Column(String, nullable=False)
    created_at = Column(DateTime(timezone=True), default=func.now())
    updated_at = Column(DateTime(timezone=True), default=func.now())

    def __init__(self, role_name):
        self.role_name = role_name,
