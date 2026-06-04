import json
import os
from task_manager.logger import setup_logger
from task_manager.config import TASKS_FILE

logger = setup_logger()


def load_tasks():
    if not os.path.exists(TASKS_FILE):
        return []
    with open(TASKS_FILE, "r") as f:
        return json.load(f)


def save_tasks(tasks):
    with open(TASKS_FILE, "w") as f:
        json.dump(tasks, f, indent=2)


def add_task(description, priority="medium"):
    tasks = load_tasks()
    task_id = max((t["id"] for t in tasks), default=0) + 1
    task = {"id": task_id, "description": description, "priority": priority, "done": False}
    tasks.append(task)
    save_tasks(tasks)
    logger.info(f"Task added: [#{task_id}] '{description}' (priority: {priority})")
    return task


def list_tasks():
    tasks = load_tasks()
    logger.info(f"Listed {len(tasks)} task(s)")
    return tasks


def delete_task(task_id):
    tasks = load_tasks()
    original_count = len(tasks)
    tasks = [t for t in tasks if t["id"] != task_id]
    if len(tasks) == original_count:
        logger.warning(f"Task #{task_id} not found")
        return False
    save_tasks(tasks)
    logger.info(f"Task #{task_id} deleted")
    return True
