"""
Task 4: Console Assistant Bot

Commands (case-insensitive):
- hello                  -> "How can I help you?"
- add <name> <phone>     -> "Contact added."
- change <name> <phone>  -> "Contact updated." (error if no such contact)
- phone <name>           -> phone number of the contact
- all                    -> all saved contacts
- close / exit           -> "Good bye!" and stop
- anything else          -> "Invalid command."

Contacts are stored in a dict {name: phone}.
Each command has its own handler function, input is parsed by parse_input.
Handlers take strings and return a string.
All print() and input() calls live only in main().
"""


def parse_input(user_input: str) -> tuple[str, ...]:
    pass  # TODO: your solution


def add_contact(args: list[str], contacts: dict[str, str]) -> str:
    pass  # TODO: your solution


def change_contact(args: list[str], contacts: dict[str, str]) -> str:
    pass  # TODO: your solution


def show_phone(args: list[str], contacts: dict[str, str]) -> str:
    pass  # TODO: your solution


def show_all(contacts: dict[str, str]) -> str:
    pass  # TODO: your solution


def main() -> None:
    contacts: dict[str, str] = {}
    print("Welcome to the assistant bot!")
    # TODO: command loop: input -> parse_input -> call the right handler


if __name__ == "__main__":
    test_contacts: dict[str, str] = {}
    command, *args = parse_input("ADD John 1234567890")
    assert command == "add"
    assert args == ["John", "1234567890"]
    assert add_contact(["John", "1234567890"], test_contacts) == "Contact added."
    assert test_contacts["John"] == "1234567890"
    assert change_contact(["John", "9999999999"], test_contacts) == "Contact updated."
    assert test_contacts["John"] == "9999999999"
    assert "9999999999" in show_phone(["John"], test_contacts)

    main()
