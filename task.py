"""Defines the Task data model."""

from datetime import datetime


class Task:
    """Represent one to-do item."""

    def __init__(self, task_id, title, description="", completed=False,
                 created_at=None):
        self.task_id = int(task_id)
        self.title = title.strip()
        self.description = description.strip()
        self.completed = bool(completed)
        # Preserve the original timestamp when loading an existing task.
        self.created_at = created_at or datetime.now().strftime("%Y-%m-%d %H:%M:%S")

    def to_dict(self):
        """Convert the task into a JSON-serializable dictionary."""
        return {
            "task_id": self.task_id,
            "title": self.title,
            "description": self.description,
            "completed": self.completed,
            "created_at": self.created_at,
        }

    @classmethod
    def from_dict(cls, data):
        """Create a Task object from a dictionary loaded from JSON."""
        return cls(
            task_id=data["task_id"],
            title=data["title"],
            description=data.get("description", ""),
            completed=data.get("completed", False),
            created_at=data.get("created_at"),
        )
