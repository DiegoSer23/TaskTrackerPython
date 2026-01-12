import json
import datetime
from typing import List, Optional

filename = "tasks.json"

class TaskTracker:
    def __init__(self, filename: str = filename):
        self.filename = filename

    def _read_tasks(self) -> List[dict]:
        try:
            with open(self.filename, "r", encoding="utf-8") as f:
                data = json.load(f)
                if isinstance(data, list):
                    return data
                return []
        except (FileNotFoundError, json.JSONDecodeError):
            return []

    def _write_tasks(self, tasks: List[dict]) -> None:
        with open(self.filename, "w", encoding="utf-8") as f:
            json.dump(tasks, f, indent=4)

    def _now_iso(self) -> str:
        return datetime.datetime.now().isoformat()

    def add_task(self, description: str) -> dict:
        tasks = self._read_tasks()
        new_id = (tasks[-1]["id"] + 1) if tasks else 1
        now = self._now_iso()
        new_task = {
            "id": new_id,
            "description": description,
            "status": "to-do",
            "createdAt": now,
            "updatedAt": now,
        }
        tasks.append(new_task)
        self._write_tasks(tasks)
        print(f"Task added successfully (ID: {new_id})")
        return new_task

    def update_task(self, id: int, description: Optional[str] = None) -> bool:
        tasks = self._read_tasks()
        for task in tasks:
            if task.get("id") == id:
                if description:
                    task["description"] = description
                task["updatedAt"] = self._now_iso()
                self._write_tasks(tasks)
                print(f"Task updated successfully (ID: {id})")
                return True
        print(f"No task found with ID: {id}")
        return False

    def mark_task(self, status: str, id: int) -> bool:
        tasks = self._read_tasks()
        for task in tasks:
            if task.get("id") == id:
                if status == "mark-in-progress":
                    task["status"] = "in-progress"
                elif status == "mark-done":
                    task["status"] = "done"
                else:
                    print(f"Unknown status command: {status}")
                    return False
                task["updatedAt"] = self._now_iso()
                self._write_tasks(tasks)
                print(f"Task {id} marked as {task['status']}")
                return True
        print(f"No task found with ID: {id}")
        return False

    def delete_task(self, id: int) -> bool:
        tasks = self._read_tasks()
        new_tasks = [t for t in tasks if t.get("id") != id]
        if len(new_tasks) == len(tasks):
            print(f"No task found with ID: {id}")
            return False
        self._write_tasks(new_tasks)
        print(f"Task deleted successfully (ID: {id})")
        return True

    def list_tasks(self, status: Optional[str] = None) -> List[str]:
        tasks = self._read_tasks()
        listed: List[str] = []
        for task in tasks:
            if status is None or task.get("status") == status:
                line = (
                    f"Task: {task.get('id')} | Description: {task.get('description')} | Status: {task.get('status')} | "
                    f"Created At: {task.get('createdAt')} | Updated At: {task.get('updatedAt')}"
                )
                listed.append(line)
                print(line)
        if not listed:
            print("No tasks found.")
        return listed