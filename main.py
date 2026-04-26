# main.py
from add_books import add_book
from show_books import show_book
from issue_books import issue_book
from return_books import return_book
from show_issued import show_issued

def library():
    print("\n" + "*"*45)
    print("      WELCOME TO THE LIBRARY SYSTEM")
    print("*"*45)

    while True:
        print("\n  -------- MAIN MENU --------")
        print("  1. Add Book")
        print("  2. Show Available Books")
        print("  3. Issue Book")
        print("  4. Return Book")
        print("  5. Show Issued / Returned Books")
        print("  6. Exit")
        print("  ---------------------------")

        choice = input("\n  Enter your choice (1-6) : ").strip()

        if not choice.isdigit():
            print("\n  [ERROR] Please enter a number between 1 and 6.")
            continue

        choice = int(choice)

        if   choice == 1 : add_book()
        elif choice == 2 : show_book()
        elif choice == 3 : issue_book()
        elif choice == 4 : return_book()
        elif choice == 5 : show_issued()
        elif choice == 6 :
            print("\n  Thank you! Goodbye.")
            break
        else:
            print("\n  [ERROR] Invalid choice. Enter between 1 and 6.")

library()