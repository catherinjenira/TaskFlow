"""Contains the business logic for managing tasks."""

from task import Task


class TaskManager:
    """Create, retrieve, complete, remove, and search tasks."""

    def __init__(self, storage):
        self.storage = storage
        self.tasks = self.storage.load_tasks()
        self.next_id = max((task.task_id for task in self.tasks), default=0) + 1

    def add_task(self, title, description=""):
        """Add a task, persist it, and return the new Task."""
        if not title or not title.strip():
            raise ValueError("Task title cannot be empty.")

        task = Task(self.next_id, title, description)
        self.tasks.append(task)
        self.next_id += 1
        self.storage.save_tasks(self.tasks)
        return task

    def get_all_tasks(self):
        """Return a copy so callers cannot accidentally replace the list."""
        return list(self.tasks)

    def complete_task(self, task_id):
        """Mark a task complete; return False if its ID does not exist."""
        task = self._find_task(task_id)
        if task is None:
            return False
        task.completed = True
        self.storage.save_tasks(self.tasks)
        return True

    def remove_task(self, task_id):
        """Remove a task by ID; return whether a task was removed."""
        task = self._find_task(task_id)
        if task is None:
            return False
        self.tasks.remove(task)
        self.storage.save_tasks(self.tasks)
        return True

    def search_tasks(self, keyword):
        """Search titles and descriptions without case sensitivity."""
        keyword = keyword.strip().casefold()
        if not keyword:
            return []
        return [
            task for task in self.tasks
            if keyword in task.title.casefold()
            or keyword in task.description.casefold()
        ]

    def get_statistics(self):
        """Return total, pending, and completed task counts."""
        completed = sum(task.completed for task in self.tasks)
        total = len(self.tasks)
        return {
            "total": total,
            "completed": completed,
            "pending": total - completed,
        }

    def _find_task(self, task_id):
        """Internal helper to find a task by its numeric ID."""
        for task in self.tasks:
            if task.task_id == task_id:
                return task
        return None
