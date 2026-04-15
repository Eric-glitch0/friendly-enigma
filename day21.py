import os
from datetime import datetime, date

tasks = {
    "Submit assignment": "2025-01-20",
    "Finish project": "2025-01-25",
    "Prepare presentation": "2025-01-18"
}

folder_name = "logs"

if not os.path.exists(folder_name):
    os.makedirs(folder_name)

file_path = os.path.join(folder_name, "task_log.txt")

with open(file_path, "a") as file:
    file.write("\nTask Log created at " + str(datetime.now()) + "\n")
    for task, deadline in tasks.items():
        file.write(task + " - deadline: " + deadline + "\n")

print("Task log saved successfully at:", file_path)
