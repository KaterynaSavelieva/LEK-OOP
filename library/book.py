from typing import Optional
from validator import Validator

class Book:
    def __init__(
        self,
        title: str,
        author: str,
        isbn: str,
        borrowed: bool = False,
        *,
        book_id: Optional[int] = None
    ):
        self.book_id = book_id # from DB

        self._title = Validator.validate_title(title)
        self._author = Validator.validate_author(author)
        self._isbn = Validator.validate_isbn(isbn)
        self._borrowed = bool(borrowed)


    @property
    def title(self) -> str:
        return self._title

    @title.setter
    def title(self, value: str) -> None:
        self._title = Validator.validate_title(value)


    @property
    def author(self) -> str:
        return self._author

    @author.setter
    def author(self, value: str) -> None:
        self._author = Validator.validate_author(value)


    @property
    def isbn(self) -> str:
        return self._isbn

    @isbn.setter
    def isbn(self, value: str) -> None:
        self._isbn = Validator.validate_isbn(value)

    @property
    def borrowed(self) -> bool:
        return self._borrowed

    @borrowed.setter
    def borrowed(self, value: bool) -> None:
        self._borrowed = bool(value)


    def is_available(self) -> bool:
        return not self._borrowed

    def show_info(self) -> None:
        status = "verliehen" if self._borrowed else "verfügbar"
        print(f"{self.title} | {self.author} | {self.isbn} | {status}")