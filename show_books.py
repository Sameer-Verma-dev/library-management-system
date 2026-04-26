
from utils import books

def show_book():
    print("\n" + "-"*45)
    print("AVAILABLE BOOKS IN LIBRARY")
    print("-"*45)

    if len(books) == 0:
        print("No books available in the library.")
    else:
        sr = 1
        for book_name, quantity in books.items():
            print(f"\nSr No    : {sr}")
            print(f"Book     : {book_name}")
            print(f"Copies   : {quantity}")
            print("\n" + "-"*40)
            sr += 1

    print("-"*45)