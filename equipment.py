"""Campus Equipment Loan System

Read README.md first: it describes what every class is supposed to do.
"""

# Task C: type ONLY the last digit of your student ID between the quotes, e.g. "4"
LAST_DIGIT = ""


class Equipment:
    """Parent class: any item that can be borrowed from the campus store"""

    total_items = 0

    def __init__(self, name, daily_fee):
        self.name = name
        self.__daily_fee = daily_fee
        self.available = True
        self.total_items = self.total_items + 1

    @classmethod
    def count_items(cls):
        return cls.total_items

    def get_daily_fee(self):
        return self.__daily_fee

    def set_daily_fee(self, new_fee):
        if new_fee >= 0:
            self.__daily_fee = new_fee

    def is_available():
        return self.available

    def mark_borrowed(self):
        self.available = False

    def mark_returned(self):
        self.available = True

    def loan_cost(self, days):
        return self.__daily_fee * days

    def __str__(self):
        return self.name + " (" + str(self.__daily_fee) + " OMR per day)"


class Laptop(Equipment):
    """Child class: a laptop also has an amount of RAM in GB"""

    def __init__(self, name, daily_fee, ram):
        self.ram = ram

    def __str__(self):
        return super().__str__() + ", RAM: " + str(self.ram) + " GB"


class Camera(Equipment):
    """Child class: a camera also has a lens and a 5 OMR cleaning charge"""

    def __init__(self, name, daily_fee, lens):
        super().__init__(name, daily_fee)
        self.lens = lens

    def loan_cost(self, days):
        return self.__daily_fee * days + 5

    def __string__(self):
        return super().__str__() + ", Lens: " + self.lens


# Task C: write your own child class here


class Member:
    """A student or staff member who borrows equipment"""

    borrowed = []

    def __init__(self, name):
        self.name = name

    def borrow(self, item_name):
        self.borrowed.append(item_name)

    def count_borrowed(self):
        return len(self.borrowed)
