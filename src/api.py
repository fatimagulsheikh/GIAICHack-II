from fastapi import FastAPI
from src.services import TaskService

app = FastAPI()
service = TaskService()

@app.get("/")
def read_root():
    return {"message": "Welcome to Todo App API!"}

@app.post("/tasks")
def add_task(title: str, description: str = ""):
    task = service.add_task(title, description)
    return task
