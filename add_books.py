from utils import books

def add_book():
    print("\n"+"-"*45)
    print("ADD A NEW BOOK")
    print("-"*45+"\n")

    book_name = input("Enter Book Name : ").strip().upper()
    quantity = (input("Enter Quantitiy : ")).strip()

    if not quantity.isdigit():
        print("\n[ERROR] please enter a valid number for quantity.")
        print("-"*45)
        return

    quantity = int(quantity)

    if quantity <= 0:
        print("\n [ERROR] Quantity must be atleast 1.")
        print("-"*45)
        return

    if book_name in books:
        books[book_name]+= quantity
        print(f"\n [SUCCESS] {quantity} more copy/copies of '{book_name}' added.")
        print(f"Total copies now available : {books[book_name]}")
    else:
        books[book_name] = quantity

    print("-"*45)

