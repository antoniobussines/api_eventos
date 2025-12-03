import requests
import time
import json

BASE_URL = "http://127.0.0.1:8000/eventos/reporte"

# Leer los task_ids desde el archivo JSON
with open("tests/task_ids.json", "r") as f:
    task_ids = json.load(f)

for task_id in task_ids:
    url = f"{BASE_URL}/{task_id}"
    response = requests.get(url)
    if response.status_code == 200:
        data = response.json()
        status = data.get("status")
        result = data.get("result")

        if status == "SUCCESS":
            print(f"[OK] {task_id} → {result}")
        else:
            print(f"[{status}] {task_id}")
    else:
        print(f"[ERROR] {task_id} → {response.status_code}")

    time.sleep(0.2)  # opcional: para no saturar el servidor
    