from app.service import TaskService
from app.storage import MemoryStorage

def main():
    storage = MemoryStorage()
    service = TaskService(storage)

    # Создаём задачи
    task1 = service.create_task("Купить молоко", "В ближайшем магазине")
    task2 = service.create_task("Сделать домашнее задание")

    print("Все задачи:")
    for task in service.get_all_tasks():
        print(f"- {task.title} (id: {task.id})")

    print("\nНевыполненные задачи:")
    for task in service.get_pending_tasks():
        print(f"- {task.title}")

    # Отмечаем задачу выполненной
    service.mark_completed(task1.id)
    print(f"\nПосле отметки выполненной:")
    for task in service.get_all_tasks():
        status = "✓" if task.completed else "✗"
        print(f"{status} {task.title}")

if __name__ == "__main__":
    main()
