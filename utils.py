"""Small helpers for validating interactive user input."""


def get_non_empty_input(prompt):
    """Keep asking until the user enters non-whitespace text."""
    while True:
        value = input(prompt).strip()
        if value:
            return value
        print("This field cannot be empty. Please try again.")


def get_task_id(prompt):
    """Read a positive integer task ID, handling invalid input."""
    while True:
        value = input(prompt).strip()
        try:
            task_id = int(value)
            if task_id <= 0:
                raise ValueError
            return task_id
        except ValueError:
            print("Please enter a valid positive whole-number task ID.")
