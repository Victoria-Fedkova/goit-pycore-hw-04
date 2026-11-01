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
    """Split user input into a lowercase command and its arguments."""
    if not user_input.strip():
        return ("",)
    cmd, *args = user_input.split()
    cmd = cmd.strip().lower()
    return cmd, *args


def add_contact(args: list[str], contacts: dict[str, str]) -> str:
    """Add a contact: add <name> <phone>."""
    if len(args) != 2:
        return "Usage: add <name> <phone>"
    name, phone = args
    contacts[name] = phone
    return "Contact added."


def change_contact(args: list[str], contacts: dict[str, str]) -> str:
    """Change the phone of an existing contact: change <name> <phone>."""
    if len(args) != 2:
        return "Usage: change <name> <phone>"
    name, phone = args
    if name not in contacts:
        return f"Contact '{name}' not found."
    contacts[name] = phone
    return "Contact updated."


def show_phone(args: list[str], contacts: dict[str, str]) -> str:
    """Return the phone of a contact: phone <name>."""
    if len(args) != 1:
        return "Usage: phone <name>"
    name = args[0]
    if name not in contacts:
        return f"Contact '{name}' not found."
    return contacts[name]


def show_all(contacts: dict[str, str]) -> str:
    """Return all contacts, one 'name: phone' per line."""
    if not contacts:
        return "No contacts saved."
    return "\n".join(f"{name}: {phone}" for name, phone in contacts.items())


def main() -> None:
    """Run the request-response loop of the assistant bot."""
    contacts: dict[str, str] = {}
    print("Welcome to the assistant bot!")

    while True:
        user_input = input("Enter a command: ")
        command, *args = parse_input(user_input)

        if command in ["close", "exit"]:
            print("Good bye!")
            break
        elif command == "hello":
            print("How can I help you?")
        elif command == "add":
            print(add_contact(args, contacts))
        elif command == "change":
            print(change_contact(args, contacts))
        elif command == "phone":
            print(show_phone(args, contacts))
        elif command == "all":
            print(show_all(contacts))
        else:
            print("Invalid command.")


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
