from collections import UserDict


class Field:
    def __init__(self, value: str) -> None:
        self.value = value
    
    def __str__(self) -> str:
        return str(self.value)


class Name(Field):
    def __init__(self, name: str) -> None:
        super().__init__(name)
 

class Phone(Field):
    def __init__(self, phone: str) -> None:
        if not Phone.is_valid_phone(phone):
            raise ValueError(f"Invalid phone number: {phone}")
        super().__init__(phone)

    @staticmethod
    def is_valid_phone(phone: str) -> bool:
        return phone.isdigit() and len(phone) == 10


class Record:
    def __init__(self, name: str) -> str:
        self.name = Name(name)
        self.phones = []

    def add_phone(self, phone_number: str) -> None:
        phone_number = str(phone_number).strip()
        self.phones.append(Phone(phone_number))

    # remove single phone number
    def remove_phone(self, phone_number: str) -> None:
        phone = self.find_phone(phone_number)
        if not phone:
            raise ValueError(f"Phone {phone_number} not found.")
        self.phones = [p for p in self.phones if p.value != phone_number]

    def edit_phone(self, current_phone: str, new_phone: str) -> None:
        phone_obj = self.find_phone(current_phone)
        if not phone_obj:
            raise ValueError(f"Phone {current_phone} not found.")
        for idx, phone in enumerate(self.phones):
            if phone.value == current_phone:
                self.phones[idx] = Phone(new_phone)
                return

    def find_phone(self, phone_num: str) -> Phone | None:
        for phone in self.phones:
            if phone.value == phone_num:
                return phone
        return None

    def __str__(self) -> str:
        return f"Contact name: {self.name.value}, phones: {"; ".join(p.value for p in self.phones)}"


class AddressBook(UserDict):
    def __init__(self) -> None:
        # left to be explicit (can be removed since UserDict initializes self.data = {})
        super().__init__() 

    def add_record(self, record: Record) -> None:
        self.data[record.name.value] = record
    
    def find(self, name: str) -> Record:
        if name not in self.data:
            raise KeyError(f"Contact \"{name}\" not found.")
        return self.data[name]

    def delete(self, name: str) -> None:
        if name not in self.data:
            raise KeyError(f"Constact \"{name}\" not found.")
        del self.data[name]