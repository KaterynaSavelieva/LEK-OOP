from typing import Optional

import pymysql
from tabulate import tabulate

from connection.storage import Storage
from validator import Validator
from book import Book
from customer import Customer
from loan import Loan


class LibraryMethods:

    def __init__(self):
        self.storage = Storage()
        self.storage.connect()


    def get_all_books(self) -> list[dict]:
        try:
            rows = self.storage.fetch_all(
                "SELECT book_id, title, author, isbn, "
                "CASE WHEN borrowed = 1 THEN 'borrowed' ELSE 'available' END AS status "
                "FROM book ORDER BY book_id"
            )
            if rows:
                print(tabulate(rows, headers="keys", tablefmt="rounded_grid"))
            else:
                print("No books found.")
            return rows
        except pymysql.MySQLError as e:
            print("Error loading books:", e)
            return []

    def get_book(self, book_id: int) -> Optional[dict]:

        try:
            row = self.storage.fetch_one(
                "SELECT * FROM book WHERE book_id = %s", (book_id,)
            )
            if row:
                print(tabulate([row], headers="keys", tablefmt="rounded_grid"))
            else:
                print("Book not found.")
            return row
        except pymysql.MySQLError as e:
            print("Error loading book:", e)
            return None

    def create_book(self, *, title: str, author: str, isbn: str) -> int | None:

        try:
            #  validate
            book = Book(title=title, author=author, isbn=isbn)

            # check if ISBN already exists
            exists = self.storage.fetch_one(
                "SELECT book_id FROM book WHERE isbn = %s", (book.isbn,)
            )
            if exists:
                print(f"Book with this ISBN already exists (ID {exists['book_id']}).")
                return exists["book_id"]


            sql = """
                INSERT INTO book (title, author, isbn, borrowed)
                VALUES (%s, %s, %s, %s)
            """
            new_id = self.storage.insert_and_get_id(
                sql, (book.title, book.author, book.isbn, int(book.borrowed))
            )
            print(f"Book created with ID {new_id}.")
            return new_id

        except pymysql.MySQLError as e:
            print("Database error while creating book:", e)
            return None
        except Exception as e:
            # validation errors etc.
            print("Error while creating book:", e)
            return None



    def create_customer(self, *, name: str) -> int | None:
        try:
            valid_name = Validator.validate_name(name)
            row = self.storage.fetch_one(
                "SELECT MAX(customer_id) AS max_id FROM customer"
            )
            max_id = row["max_id"] or 0
            next_num = max_id + 1

            customer_number = f"1{next_num:04d}"  # 10001, 0002, 0003 ...
            customer = Customer(name=valid_name, customer_number=customer_number)

            sql = """
                INSERT INTO customer (name, customer_number)
                VALUES (%s, %s)
            """
            new_id = self.storage.insert_and_get_id(
                sql, (customer.name, customer.customer_number)
            )

            print(
                f"Customer created with ID {new_id}, number {customer.customer_number}."
            )
            return new_id

        except pymysql.MySQLError as e:
            print("Database error while creating customer:", e)
            return None
        except Exception as e:
            print("Error while creating customer:", e)
            return None

    def get_all_customers(self) -> list[dict]:

        try:
            rows = self.storage.fetch_all(
                "SELECT customer_id, name, customer_number "
                "FROM customer ORDER BY customer_id"
            )
            if rows:
                print(tabulate(rows, headers="keys", tablefmt="rounded_grid"))
            else:
                print("No customers found.")
            return rows
        except pymysql.MySQLError as e:
            print("Error loading customers:", e)
            return []

    def get_customer(self, customer_id: int) -> Optional[dict]:

        try:
            row = self.storage.fetch_one(
                "SELECT * FROM customer WHERE customer_id = %s",
                (customer_id,),
            )
            if row:
                print(tabulate([row], headers="keys", tablefmt="rounded_grid"))
            else:
                print("Customer not found.")
            return row
        except pymysql.MySQLError as e:
            print("Error loading customer:", e)
            return None


    def borrow_book(
        self,
        *,
        book_id: int,
        customer_id: int,
        date_str: str
    ) -> int | None:

        try:
            #  check date format
            if not Loan.check_date(date_str):
                print("Invalid date format. Use DD.MM.YYYY.")
                return None

            # find book by ID
            book_row = self.storage.fetch_one(
                "SELECT * FROM book WHERE book_id = %s", (book_id,)
            )
            if not book_row:
                print("Book not found.")
                return None
            if book_row["borrowed"]:
                print("Book is already borrowed.")
                return None

            # find customer by ID
            cust_row = self.storage.fetch_one(
                "SELECT * FROM customer WHERE customer_id = %s",
                (customer_id,),
            )
            if not cust_row:
                print("Customer not found.")
                return None

            #  Loan object (validation + parsed date)
            loan_obj = Loan(
                book_id=book_row["book_id"],
                customer_id=cust_row["customer_id"],
                loan_date=date_str,
            )

            #  insert loan + update book status
            loan_id = self.storage.insert_and_get_id(
                "INSERT INTO loan (book_id, customer_id, loan_date) "
                "VALUES (%s, %s, %s)",
                (loan_obj.book_id, loan_obj.customer_id, loan_obj.loan_date),
            )

            self.storage.execute(
                "UPDATE book SET borrowed = 1 WHERE book_id = %s",
                (loan_obj.book_id,),
            )

            print(f"Loan created with ID {loan_id}.")
            return loan_id

        except pymysql.MySQLError as e:
            print("Database error while creating loan:", e)
            return None
        except Exception as e:
            print("Error while creating loan:", e)
            return None

    def return_book(self, *, book_id: int) -> bool:

        try:
            book_row = self.storage.fetch_one(
                "SELECT * FROM book WHERE book_id = %s", (book_id,)
            )
            if not book_row:
                print("Book not found.")
                return False

            if not book_row["borrowed"]:
                print("Book is not borrowed.")
                return False

            self.storage.execute(
                "UPDATE book SET borrowed = 0 WHERE book_id = %s",
                (book_row["book_id"],),
            )

            print(f"Book '{book_row['title']}' has been returned.")
            return True

        except pymysql.MySQLError as e:
            print("Database error while returning book:", e)
            return False


    def close(self):
        self.storage.disconnect()
