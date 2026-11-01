# GoIT Python Core - Homework 04

Homework assignment #4 from the GoIT Python Core course: files and the modular system.

## Tasks Overview

### Task 1: Salary Analysis

**File:** `task1.py`

Function `total_salary(path)` reads a text file with salaries and returns the total and the average salary.

**Requirements:**

- Each line of the file is `Full Name,salary`
- Return a tuple `(total, average)`
- Use a context manager `with` to work with the file
- Handle a missing file and badly formatted lines

**Example:**

```python
total_salary("salary_file.txt")  # (6000, 2000.0)
```

---

### Task 2: Cats Information

**File:** `task2.py`

Function `get_cats_info(path)` reads a text file with cats and returns a list of dictionaries.

**Requirements:**

- Each line of the file is `id,name,age`
- Each dictionary has keys `"id"`, `"name"`, `"age"`
- UTF-8 encoding
- Handle a missing file and badly formatted lines

**Example:**

```python
get_cats_info("cats_file.txt")
# [
#   {"id": "60b90c1c13067a15887e1ae1", "name": "Tayson", "age": "3"},
#   {"id": "60b90c2413067a15887e1ae2", "name": "Vika", "age": "1"},
#   ...
# ]
```

---

### Task 3: Directory Structure Visualization

**File:** `task3.py`

Script prints the structure of a directory passed as a command-line argument.

**Requirements:**

- Virtual environment with `colorama` installed (part of the grading)
- Path comes from `sys.argv`
- Recursive traversal with `pathlib.Path`
- Directories and files in different colors (`colorama`)
- Handle a missing path, a path that is not a directory and permission errors

**Example:**

```bash
python3 task3.py /path/to/directory
```

---

### Task 4: Console Assistant Bot

**File:** `task4.py`

Interactive console bot that manages contacts with phone numbers.

**Commands (case-insensitive):**

- `hello` - greeting
- `add [name] [phone]` - add a contact
- `change [name] [phone]` - change a phone number
- `phone [name]` - show a phone number
- `all` - show all contacts
- `close` or `exit` - exit the bot
- anything else - `Invalid command.`

Handlers take strings and return a string; all `print` and `input` calls are only in `main()`.

**Example:**

```
Welcome to the assistant bot!
Enter a command: add John 1234567890
Contact added.
Enter a command: phone John
John: 1234567890
Enter a command: exit
Good bye!
```

---

## How to Run

```bash
python3 -m venv .venv
source .venv/bin/activate
pip install -r requirements.txt

python3 task1.py
python3 task2.py
python3 task3.py .
python3 task4.py
```

`task1.py`, `task2.py` and `task4.py` contain `assert` checks that run before the main code.

## Project Structure

```
goit-pycore-hw-04/
├── task1.py           # Salary Analysis
├── task2.py           # Cats Information
├── task3.py           # Directory Visualization
├── task4.py           # Console Bot
├── salary_file.txt    # Test data for Task 1
├── cats_file.txt      # Test data for Task 2
├── requirements.txt   # colorama for Task 3
├── .gitignore
└── README.md
```
