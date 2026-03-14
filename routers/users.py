from fastapi import APIRouter,dependencies,Depends
from database import getdb
from sqlalchemy.orm import Session
from schemas import UserResponse,CreateUser
import models


router = APIRouter(prefix="/users",tags=["Users"])

# get all users 
@router.get("/",response_model=list[UserResponse])
def get_all_users(db:Session = Depends(getdb)):
    user = db.query(models.User).all()
    return user

# create user 
@router.post("/")
def creat_user(user :CreateUser,db : Session = Depends(getdb)):
    new_user = models.User(**user.model_dump())
    db.add(new_user)
    db.commit()
    db.refresh(new_user)

    return new_user





