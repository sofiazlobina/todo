import pytest
from app.service import TaskService
from app.storage import MemoryStorage
from app.models import Task

@pytest.fixture
def service():
    storage = MemoryStorage()
    return TaskService(storage)

def test_create_task(service):
    task = service.create_task("Test task")
    assert task.title == "Test task"
    assert task.id == 1

def test_get_all_tasks(service):
    service.create_task("Task 1")
    service.create_task("Task 2")
    tasks = service.get_all_tasks()
    assert len(tasks) == 2

def test_get_pending_tasks(service):
    service.create_task("Pending task")
    completed_task = service.create_task("Completed task")
    service.mark_completed(completed_task.id)
    pending = service.get_pending_tasks()
    assert len(pending) == 1
    assert pending[0].title == "Pending task"

def test_mark_completed(service):
    task = service.create_task("Task to complete")
    result = service.mark_completed(task.id)
    assert result is True
    updated_task = service.get_task(task.id)
    assert updated_task.completed is True

def test_delete_task(service):
    task = service.create_task("Task to delete")
    result = service.delete_task(task.id)
    assert result is True
    assert service.get_task(task.id) is None

def test_delete_task_storage(service):
    """Тест удаления задачи из хранилища"""
    task = service.create_task("Task to delete")
    # Проверяем, что задача существует
    assert service.get_task(task.id) is not None
    # Удаляем
    result = service.delete_task(task.id)
    assert result is True
    # Проверяем, что задачи больше нет
    assert service.get_task(task.id) is None


def test_get_nonexistent_task(service):
    """Тест получения несуществующей задачи"""
    task = service.get_task(999)  # ID, которого точно нет
    assert task is None

def test_mark_completed_nonexistent(service):
    """Тест отметки выполненной для несуществующей задачи"""
    result = service.mark_completed(999)
    assert result is False

def test_get_pending_tasks_empty(service):
    """Тест получения невыполненных задач, когда их нет"""
    # Создаём и сразу отмечаем выполненной
    task = service.create_task("Completed task")
    service.mark_completed(task.id)
    pending = service.get_pending_tasks()
    assert len(pending) == 0

def test_delete_nonexistent_task(service):
    """Тест удаления несуществующей задачи"""
    # Пытаемся удалить задачу с ID, которого нет
    result = service.delete_task(999)
    # Ожидаем False, так как задачи не существует
    assert result is False
    # Убеждаемся, что общее количество задач не изменилось
    assert len(service.get_all_tasks()) == 0

def test_delete_existing_task(service):
    """Тест удаления существующей задачи"""
    # Создаём задачу
    task = service.create_task("Task to delete")
    # Удаляем её
    result = service.delete_task(task.id)
    # Проверяем результат
    assert result is True
    # Убеждаемся, что задачи больше нет
    assert service.get_task(task.id) is None