class MemoryStorage:
    def __init__(self):
        self.tasks = {}
        self.next_id = 1

    def get_next_id(self):
        return self.next_id

    def insert_task(self, task):
        self.tasks[task['id']] = task
        self.next_id += 1

    def get_all_tasks(self):
        return list(self.tasks.values())

    def get_task(self, task_id):
        return self.tasks.get(task_id)

    def update_task(self, task_id, data):
        if task_id in self.tasks:
            self.tasks[task_id].update(data)

    def delete_task(self, task_id):
        if task_id in self.tasks:
            del self.tasks[task_id]
            return True
        return False