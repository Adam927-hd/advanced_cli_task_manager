import unittest
import os
import json
from unittest.mock import patch

# Use a temp file for tests to avoid touching real tasks.json
TEST_TASKS_FILE = "test_tasks_temp.json"


class TestTaskManager(unittest.TestCase):

    def setUp(self):
        # Redirect TASKS_FILE to test file before each test
        os.environ["TASKS_FILE_PATH"] = TEST_TASKS_FILE
        # Reload config and core so they pick up the env var
        import importlib
        import task_manager.config as cfg
        import task_manager.core as core
        cfg.TASKS_FILE = TEST_TASKS_FILE
        core.TASKS_FILE = TEST_TASKS_FILE
        if os.path.exists(TEST_TASKS_FILE):
            os.remove(TEST_TASKS_FILE)

    def tearDown(self):
        if os.path.exists(TEST_TASKS_FILE):
            os.remove(TEST_TASKS_FILE)
        os.environ.pop("TASKS_FILE_PATH", None)

    def test_add_task(self):
        from task_manager.core import add_task, load_tasks
        task = add_task("Buy groceries", "high")
        self.assertEqual(task["description"], "Buy groceries")
        self.assertEqual(task["priority"], "high")
        self.assertEqual(task["id"], 1)
        self.assertFalse(task["done"])

        tasks = load_tasks()
        self.assertEqual(len(tasks), 1)
        self.assertEqual(tasks[0]["description"], "Buy groceries")

    def test_add_multiple_tasks_increments_id(self):
        from task_manager.core import add_task
        t1 = add_task("First task")
        t2 = add_task("Second task")
        self.assertEqual(t1["id"], 1)
        self.assertEqual(t2["id"], 2)

    def test_delete_task(self):
        from task_manager.core import add_task, delete_task, load_tasks
        add_task("Task to delete")
        result = delete_task(1)
        self.assertTrue(result)
        self.assertEqual(load_tasks(), [])

    def test_delete_nonexistent_task(self):
        from task_manager.core import delete_task
        result = delete_task(999)
        self.assertFalse(result)


if __name__ == "__main__":
    unittest.main()
