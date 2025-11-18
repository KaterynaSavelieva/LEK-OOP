from typing import Optional
from validator import Validator


class Customer:
    def __init__(self, name: str, customer_number: str, customer_id: Optional[int] = None):
        self.customer_id = customer_id

        self._name = Validator.validate_name(name)
        self._customer_number = Validator.validate_customer_number(customer_number)

    @property
    def name(self) -> str:
        return self._name

    @name.setter
    def name(self, value: str) -> None:
        self._name = Validator.validate_name(value)

    @property
    def customer_number(self) -> str:
        return self._customer_number

    @customer_number.setter
    def customer_number(self, value: str) -> None:
        self._customer_number = Validator.validate_customer_number(value)


    def __str__(self) -> str:
        return (
            f"Customer(ID: {self.customer_id}, "
            f"Name: {self.name}, "
            f"Number: {self.customer_number})"
        )