"""Unit tests for TaskManager using temporary storage."""

import tempfile
import unittest
from pathlib import Path

from storage import JSONStorage
from task_manager import TaskManager


class TaskManagerTests(unittest.TestCase):
    def setUp(self):
        self.temp_dir = tempfile.TemporaryDirectory()
        data_file = Path(self.temp_dir.name) / "tasks.json"
        self.manager = TaskManager(JSONStorage(data_file))

    def tearDown(self):
        self.temp_dir.cleanup()

    def test_add_task(self):
        task = self.manager.add_task("Prepare assignment", "Finish the Python task")
        self.assertEqual(task.task_id, 1)
        self.assertEqual(len(self.manager.get_all_tasks()), 1)

    def test_empty_title_is_rejected(self):
        with self.assertRaises(ValueError):
            self.manager.add_task("   ")

    def test_complete_task(self):
        task = self.manager.add_task("Study Python")
        self.assertTrue(self.manager.complete_task(task.task_id))
        self.assertTrue(self.manager.get_all_tasks()[0].completed)

    def test_remove_task(self):
        task = self.manager.add_task("Delete me")
        self.assertTrue(self.manager.remove_task(task.task_id))
        self.assertEqual(self.manager.get_all_tasks(), [])

    def test_search_tasks(self):
        self.manager.add_task("Learn Python", "Practice classes")
        self.assertEqual(len(self.manager.search_tasks("PYTHON")), 1)
        self.assertEqual(len(self.manager.search_tasks("missing")), 0)

    def test_data_persists_after_reload(self):
        self.manager.add_task("Persistent task")
        reloaded = TaskManager(self.manager.storage)
        self.assertEqual(reloaded.get_all_tasks()[0].title, "Persistent task")


if __name__ == "__main__":
    unittest.main()
