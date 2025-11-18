from datetime import datetime, date
from typing import Optional
from pydantic import BaseModel, ValidationError, constr, field_validator


class _Rules(BaseModel):

    title:constr(pattern=r"^[A-Za-zÄÖÜäöüß0-9 ,./'-]{2,55}$") | None = None
    author: constr(pattern=r"^[A-Za-zÄÖÜäöüß' -]{2,55}$")  | None = None
    isbn: constr(pattern=r"[0-9\-]{10,17}") | None = None

    name: constr(pattern=r"^[A-Za-zÄÖÜäöüß' -]{2,55}$")  | None = None
    customer_number: constr(pattern=r"^\d{1,15}$") | None = None

    loan_date: date | None = None

    integer: int | None = None

    @field_validator("integer")
    @classmethod
    def check_integer(cls, v: int | None):
        if v is None:
            return v
        if v <= 0:
            raise ValueError("Value must be greater than 0.")
        return v

    @field_validator("title", "author", "isbn", "name", "customer_number", mode="before")
    @classmethod
    def clean_text(cls, v: Optional[str]):
        if v is None:
            return v
        return (
            v.replace("\n", " ")
             .replace("\t", " ")
             .strip()
        )

    @field_validator("loan_date", mode="before")
    @classmethod
    def parse_date(cls, v):
        """
        Accepts DD.MM.YYYY or YYYY-MM-DD. Returns datetime.date.
        """
        if v is None:
            return v

        if isinstance(v, date):
            return v

        if isinstance(v, datetime):
            return v.date()

        if isinstance(v, str):
            v = v.strip()
            # DD.MM.YYYY
            try:
                return datetime.strptime(v, "%d.%m.%Y").date()
            except ValueError:
                pass
            # YYYY-MM-DD
            try:
                return datetime.strptime(v, "%Y-%m-%d").date()
            except ValueError:
                pass

            raise ValueError("Invalid date format. Use DD.MM.YYYY or YYYY-MM-DD.")

        raise ValueError("Unsupported date value.")


class Validator:
    @staticmethod
    def _short_error(err: ValidationError, label: str):
        msg = err.errors()[0].get("msg", str(err))
        raise ValueError(f"{label}: {msg}") from None


    @staticmethod
    def validate_title(v: str) -> str:
        try:
            obj = _Rules(title=v)
            return obj.title
        except ValidationError as e:
            Validator._short_error(e, label="Title")

    @staticmethod
    def validate_author(v: str) -> str:
        try:
            obj = _Rules(author=v)
            return obj.author
        except ValidationError as e:
            Validator._short_error(e, label="Author")

    @staticmethod
    def validate_isbn(v: str) -> str:
        try:
            obj = _Rules(isbn=v)
            return obj.isbn
        except ValidationError as e:
            Validator._short_error(e, label="ISBN")


    @staticmethod
    def validate_name(v: str) -> str:
        try:
            obj = _Rules(name=v)
            return obj.name
        except ValidationError as e:
            Validator._short_error(e, label="Name")

    @staticmethod
    def validate_customer_number(v: str) -> str:
        try:
            obj = _Rules(customer_number=v)
            return obj.customer_number
        except ValidationError as e:
            Validator._short_error(e, label="Customer number")

    @staticmethod
    def validate_loan_date(v: str | date) -> date:
        try:
            obj = _Rules(loan_date=v)
            return obj.loan_date
        except ValidationError as e:
            Validator._short_error(e, label="Loan date")


    @staticmethod
    def validate_integer(v: int | str) -> int:
        try:
            obj = _Rules(integer=v)
            return obj.integer
        except ValidationError as e:
            Validator._short_error(e, "Value")


    @staticmethod
    def is_valid_date(date_str: str) -> bool:
        try:
            Validator.validate_loan_date(date_str)
            return True
        except ValueError:
            return False
