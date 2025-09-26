from sqlalchemy import (
    Column,
    Integer,
    String,
    DateTime,
    func,
    LargeBinary,
)
from app import db
from sqlalchemy.ext.declarative import declarative_base
Base: declarative_base = db.Model


class User(Base):
    __tablename__: str = "users"
    user_id = Column(Integer, primary_key=True)
    role_id = Column(Integer, nullable=False)
    user_name = Column(String, nullable=True)
    user_email = Column(String, nullable=False)
    user_img = Column(LargeBinary, nullable=True)
    user_phone =Column(String, nullable=True)
    img_content_type = Column(String, nullable=False)
    user_address = Column(String, nullable=False)
    password = Column(String, nullable=False)
    created_at = Column(DateTime(timezone=True), default=func.now())
    updated_at = Column(DateTime(timezone=True), default=func.now())