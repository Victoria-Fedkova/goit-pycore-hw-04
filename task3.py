"""
Task 3: Directory Structure Visualization

- create a virtual environment and install colorama there (graded!)
- the directory path comes from the command line: python3 task3.py <path>
- print the directory tree recursively with indentation
- directories and files in different colors (colorama)
- use pathlib.Path
- handle a missing path, a path that is not a directory, no access
"""

import sys
from pathlib import Path

from colorama import Fore, init

init(autoreset=True)


def visualize_directory(path: Path, indent: int = 0) -> None:
    """Recursively print the contents of a directory: folders blue, files green."""
    try:
        # Folders first, then files, each group sorted by name
        items = sorted(path.iterdir(), key=lambda item: (item.is_file(), item.name.lower()))
    except PermissionError:
        print(f"{' ' * indent}{Fore.RED}Немає доступу до {path.name}")
        return

    for item in items:
        if item.is_dir():
            print(f"{' ' * indent}{Fore.BLUE}📂 {item.name}")
            visualize_directory(item, indent + 4)
        else:
            print(f"{' ' * indent}{Fore.GREEN}📜 {item.name}")


def main() -> None:
    """Read the directory path from the command line, validate it and print the tree."""
    if len(sys.argv) < 2:
        print(f"{Fore.YELLOW}Використання: python task3.py <шлях до директорії>")
        sys.exit(1)

    path = Path(sys.argv[1])

    if not path.exists():
        print(f"{Fore.RED}Шлях не існує: {path}")
        sys.exit(1)

    if not path.is_dir():
        print(f"{Fore.RED}Це не директорія: {path}")
        sys.exit(1)

    print(f"{Fore.BLUE}📦 {path.resolve().name}")
    visualize_directory(path, 4)


if __name__ == "__main__":
    main()
