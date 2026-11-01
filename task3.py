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
    pass  # TODO: your solution


def main() -> None:
    pass  # TODO: read sys.argv, validate it, call visualize_directory


if __name__ == "__main__":
    main()
