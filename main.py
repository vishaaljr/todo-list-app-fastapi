from fastapi import FastAPI
from routers import users,task 
from database import base,engine
from models import User,Tasks
from fastapi.middleware.cors import CORSMiddleware
base.metadata.create_all(bind=engine)


app = FastAPI()
app.include_router(users.router)
app.include_router(task.router)

@app.get("/")
def welcome():
    return {"Message": "Welcome to todo APP!"}