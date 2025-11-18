from typing import Optional
from datetime import date
from validator import Validator


class Loan:
    def __init__(
        self,
        book_id: int,
        customer_id: int,
        loan_date: str | date,
        loan_id: Optional[int] = None,
    ):

        self.loan_id = loan_id

        self._book_id = Validator.validate_integer(book_id)
        self._customer_id = Validator.validate_integer(customer_id)
        self._loan_date = Validator.validate_loan_date(loan_date)

    @property
    def book_id(self) -> int:
        return self._book_id

    @book_id.setter
    def book_id(self, value: int) -> None:
        self._book_id = Validator.validate_integer(value)

    @property
    def customer_id(self) -> int:
        return self._customer_id

    @customer_id.setter
    def customer_id(self, value: int) -> None:
        self._customer_id = Validator.validate_integer(value)

    @property
    def loan_date(self) -> date:
        return self._loan_date

    @loan_date.setter
    def loan_date(self, value: str | date) -> None:
        self._loan_date = Validator.validate_loan_date(value)


    @staticmethod
    def check_date(date_str: str) -> bool:
        return Validator.is_valid_date(date_str)


    @staticmethod
    def check_date_format(date_str: str) -> bool:
        return Loan.check_date(date_str)


    def borrow_book(self, book) -> bool:
        if not book.borrowed:
            book.borrowed = True
            return True
        return False

    def return_book(self, book) -> None:
        book.borrowed = False

    def __str__(self) -> str:
        return (
            f"Loan(ID: {self.loan_id}, "
            f"BookID: {self.book_id}, "
            f"CustomerID: {self.customer_id}, "
            f"Date: {self.loan_date})"
        )
