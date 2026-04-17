import requests

BASE_URL = "http://localhost:8008"

def test_get_all_tasks():
    try:
        response = requests.get(f"{BASE_URL}/tasks")
        print(f"GET /tasks - Status: {response.status_code}")
        if response.status_code == 200:
            print(f"Response: {response.json()}")
        else:
            print(f"Error: {response.text}")
    except Exception as e:
        print(f"Connection error: {e}")

def test_create_task():
    # Передаём параметры как query-параметры (в URL), а не в JSON-теле
    params = {
        "title": "Test task",
        "description": "Test description"
    }
    try:
        response = requests.post(f"{BASE_URL}/tasks", params=params)
        print(f"POST /tasks - Status: {response.status_code}")
        if response.status_code == 201:
            data = response.json()
            print(f"Created task: {data}")
            return data["id"]
        else:
            print(f"Error: {response.text}")
            return None
    except Exception as e:
        print(f"Connection error: {e}")
        return None

def test_complete_task(task_id):
    if task_id:
        try:
            response = requests.put(f"{BASE_URL}/tasks/{task_id}/complete")
            print(f"PUT /tasks/{task_id}/complete - Status: {response.status_code}")
            if response.status_code == 200:
                print(f"Task {task_id} marked as completed")
            else:
                print(f"Error: {response.text}")
        except Exception as e:
            print(f"Connection error: {e}")

def test_delete_task(task_id):
    if task_id:
        try:
            response = requests.delete(f"{BASE_URL}/tasks/{task_id}")
            print(f"DELETE /tasks/{task_id} - Status: {response.status_code}")
            if response.status_code == 200:
                print(f"Task {task_id} deleted")
            else:
                print(f"Error: {response.text}")
        except Exception as e:
            print(f"Connection error: {e}")

if __name__ == "__main__":
    print("Starting API tests...\n")
    test_get_all_tasks()
    print("\n" + "-"*50 + "\n")

    task_id = test_create_task()
    print("\n" + "-"*50 + "\n")

    if task_id:
        test_complete_task(task_id)
        print("\n" + "-"*50 + "\n")
        test_delete_task(task_id)