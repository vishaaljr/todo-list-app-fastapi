from pydantic import BaseModel, EmailStr
from typing import Optional 

# Create User 
class CreateUser(BaseModel):
    name : str
    email : EmailStr

# Create Task 
class CreateTask(BaseModel):

    task_title : str
    description : Optional[str] = None 
    completed : bool = False

# Update Task
class UpdateTask(BaseModel):
    task_title : Optional[str] = None 
    description : Optional[str] = None 
    completed : Optional[bool] = None 


#  --------- RESPONSE MODEL --------- 

class TaskResponse(BaseModel):
    id : int 
    task_title : str
    description : Optional[str] = None
    completed : bool

    class Config:
        from_attributes = True

class UserResponse(BaseModel):
    id : int
    name : str
    email : EmailStr
    tasks : list[TaskResponse] = []

    class Config:
        from_attributes = True
    









