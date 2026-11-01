"""
Task 2: Cats Information

- path: path to a text file, each line is 'id,name,age'
- return: list of dicts with keys "id", "name", "age"
- use a context manager `with` and UTF-8 encoding
- handle a missing file and badly formatted lines
"""


def get_cats_info(path: str) -> list[dict[str, str]]:
    pass  # TODO: your solution


if __name__ == "__main__":
    cats_info = get_cats_info("cats_file.txt")

    assert len(cats_info) == 5
    assert cats_info[0] == {"id": "60b90c1c13067a15887e1ae1", "name": "Tayson", "age": "3"}
    assert cats_info[1] == {"id": "60b90c2413067a15887e1ae2", "name": "Vika", "age": "1"}

    print(cats_info)
