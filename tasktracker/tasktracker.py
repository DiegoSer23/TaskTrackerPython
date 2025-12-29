import json
filename = "tasks.json"

class TaskTracker:
    def __init__(self):
        self.tasks = {}

    def add_task(self, id, description, status, createdAt, updatedAt):
        #create json object to append to file
        new_task = {
            "id": id,
            "description": description,
            "status": status,
            "createdAt": createdAt,
            "updatedAt": updatedAt
            }
        with open(filename, "a") as file:
            file_data = json.load(file)
            file_data.append(new_task)
            json.dump(file_data, file, indent=4)
    
    def update_task(self, id, description=None, status=None):
        #update task in json file
        with open(filename, "w") as file:
            file_data = json.load(file)
        