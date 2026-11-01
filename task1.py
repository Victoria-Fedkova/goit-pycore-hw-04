"""
Task 1: Developer Salary Analysis

- path: path to a text file, each line is 'Full Name,salary'
- return: tuple (total, average) of all salaries
- use a context manager `with` to open the file
- handle a missing file and badly formatted lines
"""


def total_salary(path: str) -> tuple[int, float]:
    """Return (total, average) salary from a 'Full Name,salary' file."""
    rows = []

    try:
        with open(path, "r", encoding="utf-8") as file:

            for row in file:
                try:
                    _, salary = row.split(",")
                    rows.append(int(salary))
                except ValueError:
                    print("Недопустимий формат запису")

    except FileNotFoundError:
        print("Файл не знайдено")

    except OSError:
        print("Не вдалося відкрити файл")

    except UnicodeDecodeError:
        print("Неможливо розкодувати файл")

    total = sum(rows)
    average = total / len(rows) if rows else 0
    return total, average


if __name__ == "__main__":
    total, average = total_salary("salary_file.txt")
    assert total == 6000
    assert average == 2000.0

    print(f"Загальна сума заробітної плати: {total}, Середня заробітна плата: {average}")
