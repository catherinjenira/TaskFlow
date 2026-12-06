"""JSON-based persistence for TaskFlow."""

import json
from pathlib import Path

from task import Task


class JSONStorage:
    """Read and write tasks in a JSON file."""

    def __init__(self, file_path=None):
        # Resolve the data file relative to this module, not the terminal folder.
        project_dir = Path(__file__).resolve().parent
        self.file_path = Path(file_path) if file_path else project_dir / "data" / "tasks.json"
        self.file_path.parent.mkdir(parents=True, exist_ok=True)

    def load_tasks(self):
        """Load tasks; return an empty list for a new or empty data file."""
        if not self.file_path.exists():
            return []

        try:
            with self.file_path.open("r", encoding="utf-8") as file:
                data = json.load(file)
            if not isinstance(data, list):
                raise ValueError("The tasks file must contain a JSON list.")
            return [Task.from_dict(item) for item in data]
        except json.JSONDecodeError as exc:
            # Do not silently overwrite malformed data: that could destroy tasks.
            raise ValueError(
                f"Could not read {self.file_path}: invalid JSON. "
                "Please repair or restore the file."
            ) from exc
        except (KeyError, TypeError) as exc:
            raise ValueError(
                f"Could not read {self.file_path}: task data has an invalid format."
            ) from exc

    def save_tasks(self, tasks):
        """Write all tasks safely using UTF-8 and readable JSON formatting."""
        self.file_path.parent.mkdir(parents=True, exist_ok=True)
        temporary_path = self.file_path.with_suffix(".tmp")
        data = [task.to_dict() for task in tasks]

        # Write to a temporary file first to reduce the risk of a partial save.
        with temporary_path.open("w", encoding="utf-8") as file:
            json.dump(data, file, indent=4, ensure_ascii=False)
        temporary_path.replace(self.file_path)
