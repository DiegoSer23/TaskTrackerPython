import json
import datetime
filename = "tasks.json"

class TaskTracker:
    def __init__(self):
        self.tasks = {}

    def add_task(self, id, description, status):
        #create json object to append to file
        new_task = {
            "id": id,
            "description": description,
            "status": status,
            "createdAt": datetime.datetime.now(),
            "updatedAt": datetime.datetime.now()
            }
        with open(filename, "w") as file:
            file_data = json.load(file)
            file_data.append(new_task)
            json.dump(file_data, file, indent=4)
    
    def update_task(self, id, description=None, status=None):
        #update task in json file
        with open(filename, "w") as file:
            file_data = json.load(file)
            for task in file_data:
                if task["id"] == id:
                    if description:
                        task["description"] = description
                    if status:
                        task["status"] = status
                    task["updatedAt"] = datetime.datetime.now()
            json.dump(file_data, file, indent=4)

    def delete_task(self, id):
        #delete task from json file
        with open(filename, "w") as file:
            file_data = json.load(file)
            file_data = [task for task in file_data if task["id"] != id]
            json.dump(file_data, file, indent=4)

    def list_tasks(self, status=None):
        #list all tasks from json file
        listed_tasks = []
        with open(filename, "r") as file:
            file_data = json.load(file)
            if not status:
                for task in file_data:
                    listed_tasks.append("Task: {} | Description: {} | Status: {} | Created At: {} | Updated At: {}".format(task["id"], task["description"], task["status"], task["createdAt"], task["updatedAt"]))
            else:
                for task in file_data:
                    if task["status"] == status:
                        listed_tasks.append("Task: {} | Description: {} | Status: {} | Created At: {} | Updated At: {}".format(task["id"], task["description"], task["status"], task["createdAt"], task["updatedAt"]))
        return listed_tasks