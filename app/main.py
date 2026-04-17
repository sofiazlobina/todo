from fastapi import FastAPI, HTTPException
from app.service import TaskService
from app.storage import MemoryStorage
from app.models import Task

app = FastAPI(title="Todo API", version="1.0.0")
service = TaskService(MemoryStorage())

@app.get("/tasks", response_model=list[Task])
def get_all_tasks():
    return service.get_all_tasks()

@app.get("/tasks/pending", response_model=list[Task])
def get_pending_tasks():
    return service.get_pending_tasks()

@app.post("/tasks", response_model=Task, status_code=201)
def create_task(title: str, description: str = None):
    task = service.create_task(title, description)
    return task

@app.put("/tasks/{task_id}/complete", response_model=Task)
def complete_task(task_id: int):
    if service.mark_completed(task_id):
        return service.get_task(task_id)
    raise HTTPException(status_code=404, detail="Task not found")

@app.delete("/tasks/{task_id}")
def delete_task(task_id: int):
    if service.delete_task(task_id):
        return {"status": "deleted", "task_id": task_id}
    raise HTTPException(status_code=404, detail="Task not found")