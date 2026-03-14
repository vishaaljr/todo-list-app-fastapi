from sqlalchemy import Integer,Column,String,Boolean,ForeignKey
from sqlalchemy.orm import relationship
from database import base


class User(base):
    __tablename__ = "users"

    id = Column(Integer,primary_key=True,index=True)
    name = Column(String,nullable=False)
    email = Column(String,unique=True,index=True)

    tasks = relationship("Tasks",back_populates="owner")


class Tasks(base):
    __tablename__ = "tasks"

    id = Column(Integer,primary_key=True,index=True)
    task_title = Column(String,nullable=False)
    description = Column(String)
    completed = Column(Boolean)


    user_id = Column(Integer, ForeignKey("users.id"))
    owner = relationship("User",back_populates="tasks")