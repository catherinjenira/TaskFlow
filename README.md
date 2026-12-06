# TaskFlow – Python CLI To-Do Manager

TaskFlow is a command-line To-Do List Manager built with Python. It lets users add,
view, complete, remove, and search tasks. It also displays task statistics and saves
tasks locally in a JSON file so they remain available after the application closes.

## Features

- Add tasks with a required title and optional description.
- View all tasks with their status, ID, and creation date.
- Mark tasks as completed.
- Remove tasks by ID.
- Search task titles and descriptions (case-insensitive).
- Display total, pending, and completed task counts.
- Persist tasks in `data/tasks.json`.
- Validate user input and report invalid menu choices.
- Automated unit tests using Python's built-in `unittest` module.

## Requirements

- Python 3.10 or later.
- No third-party packages are required.

`requirements.txt` is intentionally empty because the project uses only Python's
standard library.

## Project structure

```text
TaskFlow/
├── main.py
├── task.py
├── task_manager.py
├── storage.py
├── utils.py
├── data/
│   └── tasks.json
├── tests/
│   └── test_task_manager.py
├── README.md
└── requirements.txt
```

## Setup and run

1. Install Python 3.10 or later.
2. Open a terminal in the `TaskFlow` project directory.
3. (Optional) Create and activate a virtual environment:

   **Windows**
   ```cmd
   python -m venv venv
   venv\\Scripts\\activate
   ```

   **macOS/Linux**
   ```bash
   python3 -m venv venv
   source venv/bin/activate
   ```

4. Run the application:

   ```bash
   python main.py
   ```

The application creates the `data` directory and JSON file automatically when needed.

## How to use

Choose an option from the menu:

1. **Add a new task** – enter a title and optionally a description.
2. **View all tasks** – see every task and its current status.
3. **Mark a task as completed** – enter the task ID shown in the task list.
4. **Remove a task** – enter the ID of the task to delete.
5. **Search tasks** – search the title and description using a keyword.
6. **View task statistics** – see total, pending, and completed counts.
7. **Exit** – close the application. Changes are saved after each modification.

## Design decisions

- **Separation of concerns:** `main.py` handles the menu and user interaction;
  `task_manager.py` contains task operations; `storage.py` handles persistence;
  `task.py` defines the task data model; and `utils.py` contains input helpers.
- **Object-oriented design:** `Task` represents an individual task and
  `TaskManager` manages the collection of tasks.
- **JSON persistence:** JSON is human-readable and supported by Python's standard
  library, so no database installation is needed for this small application.
- **Stable task IDs:** IDs are generated incrementally from the largest existing ID,
  so deleting a task does not cause another task's ID to change.
- **Safe saving:** data is written to a temporary file and then replaced into place
  to reduce the chance of leaving a partially written JSON file.
- **Input validation:** empty task titles are rejected, task IDs must be positive
  integers, and invalid menu choices are handled without crashing.
- **Data protection:** malformed JSON is reported instead of silently replacing
  the user's task data with an empty list.

## Testing

Run the automated tests from the project directory:

```bash
python -m unittest discover -s tests -v
```

Manual test scenarios:

1. Add a task with a title and description; view tasks and confirm it appears.
2. Add a task with a blank title; confirm the application asks again.
3. Complete a task using its ID; confirm its status changes to Completed.
4. Enter a non-existent ID when completing or removing; confirm a helpful message.
5. Search using part of a title with different letter casing.
6. Remove a task and confirm it no longer appears.
7. Exit and restart the application; confirm remaining tasks are still present.
8. Enter an invalid menu choice such as `abc` or `9`; confirm the application
   displays an error and returns to the menu.

## Pseudocode

```text
START
    create JSON storage
    load saved tasks into TaskManager

    REPEAT
        display menu
        read user's choice

        IF choice is Add:
            read and validate title
            read optional description
            create task and save
        ELSE IF choice is View:
            display all tasks
        ELSE IF choice is Complete:
            read task ID and update status
        ELSE IF choice is Remove:
            read task ID and delete task
        ELSE IF choice is Search:
            read keyword and display matches
        ELSE IF choice is Statistics:
            calculate and display task counts
        ELSE IF choice is Exit:
            stop application
        ELSE:
            display invalid-choice message
    UNTIL user exits
END
```

## Limitations and possible future improvements

- Tasks are stored locally on one computer; there is no cloud synchronization.
- There are no due dates, priorities, reminders, or user accounts.
- The JSON file is intended for a single running application instance.

Possible future enhancements include task priorities, due dates, sorting, and export to CSV.
