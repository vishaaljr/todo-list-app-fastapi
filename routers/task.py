from fastapi import APIRouter,Depends,HTTPException
from schemas import CreateTask,TaskResponse,UpdateTask
from sqlalchemy.orm import Session
from database import getdb
from typing import List,Optional
import models

router = APIRouter(tags=["task"])

# Create a task
@router.post("/users/{user_id}/task")
def create_task(user_id:int,task:CreateTask,db:Session = Depends(getdb)):

    user = db.query(models.User).filter(models.User.id == user_id).first()
    if not user:
        raise HTTPException(status_code=404,detail="user not found")

    task = models.Tasks(**task.model_dump(),user_id=user_id)

    db.add(task)
    db.commit()
    db.refresh(task)

    return task


#  GET all task from user / by completed status


@router.get("/users/{user_id}/task",response_model=List[TaskResponse])
def get_all_tasks(user_id:int,completed:Optional[bool]=None,db:Session=Depends(getdb)):
    user = db.query(models.User).filter(models.User.id==user_id).first()
    if not user:
        raise HTTPException(status_code=404,detail="user not found")
    
    query = db.query(models.Tasks).filter(models.Tasks.user_id==user_id)
    if completed is not None:
        query = query.filter(models.Tasks.completed==completed)

    return query.all()

@router.patch("/users/{user_id}/tasks/{task_id}")
def update_task(user_id:int,task_id:int,task:UpdateTask,db:Session=Depends(getdb)):

    db_task = db.query(models.Tasks).filter(models.Tasks.user_id==user_id,
                                            models.Tasks.id==task_id).first()
    if not db_task:
        raise HTTPException(status_code=404,detail="task not found!")
    
    updated_data = task.model_dump(exclude_unset=True)

    for key, value in updated_data.items():
        setattr(db_task, key, value)

    db.commit()
    db.refresh(db_task)

    return db_task

@router.delete("/users/{user_id}/tasks/{task_id}")

def delete_task(user_id:int,task_id:int,db:Session=Depends(getdb)):

    db_task = db.query(models.Tasks).filter(models.Tasks.user_id==user_id,
                                            models.Tasks.id==task_id).first()
    if not db_task:
        raise HTTPException(status_code=404,detail="task not found!")
    
    db.delete(db_task)
    db.commit()
    # db.refresh(db_task)

    return {"Deleted":db_task}
    




    
    

