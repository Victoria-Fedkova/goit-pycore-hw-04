"""
Task 2: Cats Information

- path: path to a text file, each line is 'id,name,age'
- return: list of dicts with keys "id", "name", "age"
- use a context manager `with` and UTF-8 encoding
- handle a missing file and badly formatted lines
"""


def get_cats_info(path: str) -> list[dict[str, str]]:
    """Return a list of cats {"id", "name", "age"} from an 'id,name,age' file."""
    rows = []

    try:
        with open(path, "r", encoding="utf-8") as file:
            for row in file:
                try:
                    cat_id, name, age = (part.strip() for part in row.split(","))
                    rows.append({"id": cat_id, "name": name, "age": age})
                except ValueError:
                    print("Недопустимий формат запису")

    except FileNotFoundError:
        print("Файл не знайдено")

    except OSError:
        print("Не вдалося відкрити файл")

    except UnicodeDecodeError:
        print("Неможливо розкодувати файл")

    return rows


if __name__ == "__main__":
    cats_info = get_cats_info("cats_file.txt")

    assert len(cats_info) == 5
    assert cats_info[0] == {"id": "60b90c1c13067a15887e1ae1", "name": "Tayson", "age": "3"}
    assert cats_info[1] == {"id": "60b90c2413067a15887e1ae2", "name": "Vika", "age": "1"}

    print(cats_info)
