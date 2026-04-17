from app.models import Task
from typing import List, Optional

class TaskService:
    def __init__(self, storage):
        self.storage = storage

    def create_task(self, title: str, description: Optional[str] = None) -> Task:
        task_id = self.storage.get_next_id()
        task = Task(id=task_id, title=title, description=description)
        self.storage.insert_task(task.model_dump())
        return task

    def get_all_tasks(self) -> List[Task]:
        tasks_data = self.storage.get_all_tasks()
        return [Task(**task) for task in tasks_data]

    def get_pending_tasks(self) -> List[Task]:
        all_tasks = self.get_all_tasks()
        return [task for task in all_tasks if not task.completed]

    def get_task(self, task_id: int) -> Optional[Task]:
        task_data = self.storage.get_task(task_id)
        if task_data:
            return Task(**task_data)
        return None

    def mark_completed(self, task_id: int) -> bool:
        task = self.get_task(task_id)
        if task:
            self.storage.update_task(task_id, {'completed': True})
            return True
        return False

    def delete_task(self, task_id: int) -> bool:
        return self.storage.delete_task(task_id)