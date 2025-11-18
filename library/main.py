# This is a sample Python script.

# Press Umschalt+F10 to execute it or replace it with your code.
# Press Double Shift to search everywhere for classes, files, tool windows, actions, and settings.


def print_hi(name):
    # Use a breakpoint in the code line below to debug your script.
    print(f'Hi, {name}')  # Press Strg+F8 to toggle the breakpoint.


# Press the green button in the gutter to run the script.
if __name__ == '__main__':
    print_hi('PyCharm')

# See PyCharm help at https://www.jetbrains.com/help/pycharm/
from library_methods import LibraryMethods
from input_helpers import get_int_input, pause


def main() -> None:
    lib = LibraryMethods()

    while True:
        print("\n====================")
        print(" BOOKBUDDY")
        print("[1] Add new book")
        print("[2] Add new customer")
        print("[3] Borrow book")
        print("[4] Return book")
        print("[5] Show all books")
        print("[6] Show book by id")
        print("[7] Show all customers")
        print("[0] Exit")

        choice = input("Select option: ").strip()

        match choice:
            case "1":
                print("\n--- Add new book ---")
                title = input("Title: ").title().strip()
                author = input("Author: ").title().strip()
                isbn = input("ISBN: ").strip()
                lib.create_book(title=title, author=author, isbn=isbn)
                pause()

            case "2":
                print("\n--- Add new customer ---")
                name = input("Name: ").title().strip()
                lib.create_customer(name=name)
                pause()

            case "3":
                print("\n--- Borrow book ---")
                # we use IDs, not ISBN / customer_number
                book_id = get_int_input("Book ID: ")
                customer_id = get_int_input("Customer ID: ")
                date_str = input("Loan date (DD.MM.YYYY): ").strip()
                lib.borrow_book(book_id=book_id, customer_id=customer_id, date_str=date_str)
                pause()

            case "4":
                print("\n--- Return book ---")
                book_id = get_int_input("Book ID to return: ")
                lib.return_book(book_id=book_id)
                pause()

            case "5":
                print("\n--- All books ---")
                lib.get_all_books()
                pause()

            case "6":
                print("\n--- Show book by id ---")
                book_id = get_int_input("Book ID: ")
                lib.get_book(book_id)
                pause()

            case "7":
                print("\n--- All customers ---")
                lib.get_all_customers()
                pause()

            case "0":
                print("Goodbye!")
                lib.close()
                break

            case _:
                print("Invalid option, try again.")
                pause()


if __name__ == "__main__":
    main()
