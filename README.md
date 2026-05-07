# CLI To Do List

A simple command-line To Do List application built with Python. This project lets the user store tasks in a JSON file, view saved tasks, mark tasks as completed, and delete tasks through a text-based menu.

## Project Overview

This project is a beginner-friendly task manager that runs in the terminal. It is organized into small Python files, with each file handling a specific part of the application:

- `main.py` handles the main menu and user interaction flow.
- `storage.py` handles loading, saving, viewing, updating, and deleting tasks.
- `tasks.py` handles user input for creating, updating, and deleting task records.
- `tasks.json` stores the tasks data in JSON format.

## Features

- Add a new task
- View all saved tasks
- Mark a task as completed
- Delete a task
- Automatically create the JSON file if it does not exist

## How The Program Works

When the program starts, it shows a task manager menu in an infinite loop. On each loop:

1. The menu is displayed.
2. The user chooses an option from the menu.
3. If the user chooses `5`, the program prints a thank-you message and exits.
4. For other options, the user is asked to enter a file name.
5. The program adds `.json` to that file name.
6. Based on the selected option, the related function is called.

The program keeps running until the user chooses option `5` to quit.

## Menu Options

The application currently provides these options:

- `1` -> Add Task
- `2` -> View Task
- `3` -> Mark Task as completed
- `4` -> Delete a Task
- `5` -> Quit

If the user enters a non-numeric value for the menu option, the program catches the `ValueError` and prints an error message instead of crashing.

## File Structure

```text
CLI To Do List/
|-- main.py
|-- storage.py
|-- tasks.py
|-- tasks.json
|-- README.md
```

## Code Explanation

### `main.py`

This is the entry point of the project.

Responsibilities:

- Prints the title `====== Task Manager =======`
- Displays the menu inside `main()`
- Reads the selected option
- Exits immediately when the user selects option `5`
- For options `1` to `4`, asks the user for the file name
- Adds `.json` to the file name entered by the user
- Calls the correct function from `storage.py`
- Stops the loop when the user selects quit

Imported behavior:

- `from storage import *`

Functions used from `storage.py`:

- `add_tasks(filename)`
- `view_tasks(filename)`
- `mark_completed(filename)`
- `deleted(filename)`

### `storage.py`

This file contains the main business logic for working with task data.

#### `load_tasks(filename)`

Purpose:

- Checks whether the JSON file exists
- If the file does not exist, it creates the file and stores an empty list `[]`
- If the file exists, it reads the JSON data and returns it
- If reading fails, it returns an empty list to avoid crashing

Important note:

- The function uses a broad `except`, so any reading/parsing error results in returning an empty list

#### `save(filename, tasks)`

Purpose:

- Saves the current task list into the JSON file
- Overwrites the file with the latest task list
- Returns the message: `Change is confirmed`

#### `add_tasks(filename)`

Purpose:

- Loads existing tasks
- Decides the next task ID
- Calls `add(next_id)` from `tasks.py`
- Appends the new task to the task list
- Saves the updated list

How task IDs are generated:

- If there are existing tasks, the next ID is `max(existing IDs) + 1`
- If there are no tasks, the first ID is `1`

#### `view_tasks(filename)`

Purpose:

- Loads all tasks from the JSON file
- If tasks exist, prints each task key and value
- Prints a separator line after each task
- If no tasks exist, prints an empty list `[]`

Output format example:

```text
Title : Study Python
ID : 1
Completed : False
==========================
```

#### `mark_completed(filename)`

Purpose:

- Loads tasks
- Checks if the file is empty
- Shows all tasks to help the user choose one
- Calls `update()` from `tasks.py` to get the task ID
- Searches for the matching task
- If the task is not already completed, sets `Completed` to `True`
- Saves the updated list only when the selected task is newly marked complete

Behavior detail:

- If the file has no tasks, it prints `File is empty`
- If the selected task is already completed, it prints `Task is already Completed`
- If a matching task is found and was not completed before, it prints `Change is confirmed` and stops the loop
- If a matching task is found but was already completed, it prints `Task is already Completed` and stops the loop
- If no matching ID is found after checking all tasks, the `else` block prints `Id not found`

#### `deleted(filename)`

Purpose:

- Loads tasks
- Checks if the file is empty
- Shows all tasks
- Calls `delete()` from `tasks.py` to get the task ID
- Removes the matching task from the list
- Saves the updated list

Behavior detail:

- If the file has no tasks, it prints `File is empty`
- When a matching ID is found, the task is removed and `Change is confirmed` is printed
- When a matching ID is found, the loop stops after deletion
- If no matching ID is found after checking all tasks, the `else` block prints `Id not found`

### `tasks.py`

This file handles direct user input related to task data.

#### `add(next_id)`

Purpose:

- Creates a dictionary for a new task
- Asks the user to enter the task title
- Sets the task ID using the provided `next_id`
- Sets `Completed` to `False`
- Returns the created dictionary

Returned task structure:

```python
{
    "Title": "Task name",
    "ID": 1,
    "Completed": False
}
```

#### `update()`

Purpose:

- Asks the user for the ID of the task to mark as complete
- Repeats until the user enters a valid number
- Returns that ID as an integer

Validation behavior:

- If the user enters a non-numeric value, it prints `Please enter number`

#### `delete()`

Purpose:

- Asks the user for the ID of the task to delete
- Repeats until the user enters a valid number
- Returns that ID as an integer

Validation behavior:

- If the user enters a non-numeric value, it prints `Please enter number`

## Data Format

Tasks are stored as a JSON list of dictionaries. Each task contains:

- `Title`: the task name
- `ID`: a unique integer ID
- `Completed`: a boolean value (`true` or `false` in JSON)

Example:

```json
[
  {
    "Title": "claude",
    "ID": 2,
    "Completed": true
  }
]
```

## How To Run

Make sure Python is installed, then run:

```powershell
python main.py
```

You will then interact with the menu in the terminal.

## Example Usage Flow

Example session:

```text
====== Task Manager =======
1 => Add Task
2 => View Task
3 => Mark Task as completed
4 => Delete a Task
5 => Quit
Choose option : 1
Enter file name : tasks
Enter Title of task : Learn JSON
Change is confirmed
```

## Current Design Notes

This README describes the project exactly as the current code behaves. A few important implementation details:

- The program asks for the menu option first, then asks for the file name only for options `1` to `4`.
- The program accepts custom file names, not only `tasks.json`.
- The JSON file is created automatically if it does not exist.
- Viewing tasks prints raw key-value pairs instead of a numbered formatted list.
- If there are no tasks to display, `view_tasks()` prints `[]`.
- Completion and deletion are based on task `ID`.
- The task-creation function in `tasks.py` is now named `add()` instead of `Add()`.
- `update()` and `delete()` now protect against non-numeric ID input by looping until a number is entered.
- In `mark_completed()`, already completed tasks print `Task is already Completed`.
- In `mark_completed()` and `deleted()`, a `for ... else` structure is used with `break`, so `Id not found` only prints when no matching task is found.

## Strengths Of The Project

- Clear separation between menu logic, storage logic, and task input logic
- Uses JSON for simple persistent storage
- Easy to understand for beginners
- Good practice for functions, files, loops, input handling, and basic CRUD operations

## Possible Future Improvements

If you continue developing this project later, possible improvements could include:

- Prevent empty task titles
- Improve menu formatting and spacing
- Show a friendlier message when no tasks are found
- Replace `from storage import *` with explicit imports
- Add task editing support
- Add due dates or priority levels

## Summary

This project is a simple CLI-based task manager that demonstrates:

- Python file organization
- Function-based program structure
- Reading and writing JSON data
- Basic CRUD operations
- User input handling in the terminal

It is a solid small project for practicing Python fundamentals and understanding how a command-line application can persist data between runs.
