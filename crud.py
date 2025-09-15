from fastapi import APIRouter, HTTPException
from pydantic import BaseModel
from typing import Optional
import pandas as pd
from sqlalchemy import text
from load import load_to_sql

router = APIRouter()
engine = load_to_sql()   # ✅ create engine

# Pydantic model
class Task(BaseModel):
    title: str
    description: Optional[str] = None
    status: Optional[str] = "Pending"
    priority: Optional[str] = "Medium"
    due_date: Optional[str] = None   # e.g. "2025-09-20"

# CREATE
@router.post("/tasks/")
def create_task(task: Task):
    query = text("""
        INSERT INTO Tasks (title, description, status, priority, due_date)
        VALUES (:title, :description, :status, :priority, :due_date)
    """)
    with engine.begin() as conn:
        conn.execute(query, {
            "title": task.title,
            "description": task.description,
            "status": task.status,
            "priority": task.priority,
            "due_date": task.due_date
        })
    return {"message": "✅ Task created successfully"}

# READ ALL
@router.get("/tasks/")
def read_tasks():
    df = pd.read_sql("SELECT * FROM Tasks", engine)
    return df.to_dict(orient="records")

# READ ONE
@router.get("/tasks/{task_id}")
def read_task(task_id: int):
    query = text("SELECT * FROM Tasks WHERE task_id = :task_id")
    df = pd.read_sql(query, engine, params={"task_id": task_id})
    if df.empty:
        raise HTTPException(status_code=404, detail="Task not found")
    return df.to_dict(orient="records")[0]

# UPDATE
@router.put("/tasks/{task_id}")
def update_task(task_id: int, task: Task):
    query = text("""
        UPDATE Tasks
        SET title=:title, description=:description, status=:status, priority=:priority, due_date=:due_date
        WHERE task_id=:task_id
    """)
    with engine.begin() as conn:
        result = conn.execute(query, {
            "title": task.title,
            "description": task.description,
            "status": task.status,
            "priority": task.priority,
            "due_date": task.due_date,
            "task_id": task_id
        })
        if result.rowcount == 0:
            raise HTTPException(status_code=404, detail="Task not found")
    return {"message": "✅ Task updated successfully"}

# DELETE
@router.delete("/tasks/{task_id}")
def delete_task(task_id: int):
    query = text("DELETE FROM Tasks WHERE task_id = :task_id")
    with engine.begin() as conn:
        result = conn.execute(query, {"task_id": task_id})
        if result.rowcount == 0:
            raise HTTPException(status_code=404, detail="Task not found")
    return {"message": "🗑️ Task deleted successfully"}
