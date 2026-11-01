"""
Task 1: Developer Salary Analysis

- path: path to a text file, each line is 'Full Name,salary'
- return: tuple (total, average) of all salaries
- use a context manager `with` to open the file
- handle a missing file and badly formatted lines
"""


def total_salary(path: str) -> tuple[int, float]:
    pass  # TODO: your solution


if __name__ == "__main__":
    total, average = total_salary("salary_file.txt")
    assert total == 6000
    assert average == 2000.0

    print(f"Загальна сума заробітної плати: {total}, Середня заробітна плата: {average}")
