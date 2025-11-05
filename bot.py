#
#
#
from collections import UserDict


#
#
#
class Field:
    def __init__(self, value):
        self.value = value

    def __str__(self):
        return str(self.value)


class Name(Field):
    pass


class Phone(Field):
    def __init__(self, value):
        if not self.validate(value):
            raise ValueError("Invalid phone number: must be 10 digits.")
        super().__init__(value)

    @staticmethod
    def validate(phone_number: str) -> bool:
        return len(phone_number) == 10 and phone_number.isdigit()


class Record:
    def __init__(self, name):
        self.name = Name(name)
        self.phones = []

    def add_phone(self, phone_number: str):
        phone = Phone(phone_number)
        self.phones.append(phone)

    def edit_phone(self, old_phone_number: str, new_phone_number: str):
        phone_to_edit = self.find_phone(old_phone_number)
        if phone_to_edit:
            new_phone = Phone(new_phone_number)
            index = self.phones.index(phone_to_edit)
            self.phones[index] = new_phone
        else:
            raise ValueError(f"Phone number {old_phone_number} not found.")

    def find_phone(self, phone_number: str):
        for phone in self.phones:
            if phone.value == phone_number:
                return phone
        return None

    def remove_phone(self, phone_number: str):
        phone_to_remove = self.find_phone(phone_number)
        if phone_to_remove:
            self.phones.remove(phone_to_remove)
        else:
            raise ValueError(f"Phone number {phone_number} not found.")

    def __str__(self):
        phone_list = "; ".join(p.value for p in self.phones)
        return f"Contact name: {self.name.value}, phones: {phone_list}"


class AddressBook(UserDict):
    def add_record(self, record: Record):
        name_key = record.name.value
        self.data[name_key] = record

    def find(self, name: str) -> Record:
        # Повертає Record або None
        return self.data.get(name)

    def delete(self, name: str):
        if name in self.data:
            del self.data[name]
        else:
            raise KeyError(f"Contact {name} not found.")


def input_error(func):
    """
    Декоратор, ловить помилки з розпакування (ValueError),
    помилки пошуку (KeyError), помилки індексів (IndexError)
    та помилки валідації від Phone (ValueError).
    """

    def inner(*args, **kwargs):
        try:
            return func(*args, **kwargs)
        except ValueError as e:
            return str(e)
        except KeyError as e:
            return f"Contact not found: {e}"
        except IndexError:
            return "Invalid arguments. Please provide full info."

    return inner


@input_error
def add_contact(args, book: AddressBook):
    """
    Додає контакт до AddressBook
    """
    name, phone = args

    record = book.find(name)
    if not record:
        record = Record(name)
        record.add_phone(phone)
        book.add_record(record)
        return f"Contact '{name}' added."
    else:
        record.add_phone(phone)
        return f"Phone '{phone}' added to contact '{name}'."


@input_error
def change_contact(args, book: AddressBook):
    """
    Змінює існуючий телефон для контакту
    """
    name, old_phone, new_phone = args
    record = book.find(name)
    if record:
        record.edit_phone(old_phone, new_phone)
        return f"Contact '{name}' updated: {old_phone} -> {new_phone}."
    else:
        raise KeyError(name)


@input_error
def show_phone(args, book: AddressBook):
    """
    Показує телефони для даного контакту
    """
    name = args[0]
    record = book.find(name)
    if record:
        return str(record)
    else:
        raise KeyError(name)


def show_all(book: AddressBook):
    """
    Показує всі контакти в книзі
    """
    if not book.data:
        return "No contacts found."
    return "\n".join(str(record) for record in book.data.values())


def parse_input(user_input):
    """
    Парсер команд
    """
    parts = user_input.split()
    if not parts:
        return None, []
    cmd = parts[0].strip().lower()
    args = parts[1:]
    return cmd, args


def main():
    """
    Головний цикл бота
    """
    book = AddressBook()

    print("Welcome to the assistant bot!")

    while True:
        user_input = input("Enter a command: ")

        parsed_data = parse_input(user_input)
        if not parsed_data[0]:
            print("Invalid command. Please try again.")
            continue

        command, args = parsed_data

        if command in ["close", "exit"]:
            print("Good bye!")
            break
        elif command == "hello":
            print("How can I help you?")

        elif command == "add":
            print(add_contact(args, book))

        elif command == "change":
            print(change_contact(args, book))

        elif command == "phone":
            print(show_phone(args, book))

        elif command == "all":
            print(show_all(book))

        else:
            print("Invalid command.")


if __name__ == "__main__":
    main()
