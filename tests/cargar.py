import requests
import time
import json

URL = "http://127.0.0.1:8000/eventos/reporte"
NUM_PETICIONES = 100
task_ids = []

for i in range(NUM_PETICIONES):
    response = requests.get(URL)
    if response.status_code == 200:
        data = response.json()
        if "task_id" in data:
            task_ids.append(data["task_id"])
            print(f"[{i+1}] Tarea enviada: {data['task_id']}")
        else:
            print(f"[{i+1}] Respuesta inesperada: {data}")
    else:
        print(f"[{i+1}] Error: {response.status_code}")
    time.sleep(0.05)  # opcional: para no saturar altiro

# Guardar los task_id en un archivo JSON
with open("tests/task_ids.json", "w") as f:
    json.dump(task_ids, f, indent=2)

print(f"\nTotal de tareas encoladas: {len(task_ids)}")
print("Task IDs guardados en tests/task_ids.json")
