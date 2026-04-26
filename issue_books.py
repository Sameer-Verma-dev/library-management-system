from utils import books, issued_books , next_issue_id
import datetime
import utils


def issue_book():
    print("-"*45)
    print("ISSUE A BOOK")
    print("-"*45)


    book_name    = input("  Enter Book Name    : ").strip().upper()
    student_name = input("  Enter Student Name : ").strip().title()

    # Checking if book exists and is available
    if book_name not in books or books[book_name] == 0:
        print(f"\n  [SORRY] '{book_name}' is not available right now.")
        print("-"*45)
        return

    # Check if this student already has this book
    for record in issued_books.values():
        if record["student_name"].upper() == student_name.upper() and record["book"] == book_name:
            print(f"\n  [INFO] '{book_name}' is already issued to {student_name}.")
            print("-"*45)
            return

    issue_date = datetime.date.today()
    due_date   = issue_date + datetime.timedelta(days=30)

    new_id = utils.next_issue_id
    issued_books[new_id] = {
        "student_name" : student_name,
        "book"         : book_name,
        "issue_date"   : str(issue_date),
        "due_date"     : str(due_date)
    }
    utils.next_issue_id += 1
    books[book_name] -= 1


    print("\n" + "="*45)
    print("BOOK ISSUED SUCCESSFULLY")
    print("-"*45)
    print(f"Issue ID     : {new_id}")
    print(f"Book         : {book_name}")
    print(f"Student      : {student_name}")
    print(f"Issue Date   : {issue_date}")
    print(f"Return By    : {due_date}")
    print("\n  FINE STRUCTURE (if returned late) :")
    print("  -------------------------------------")
    print("  Week 1  (Day 31-37)  :  Rs. 10/day")
    print("  Week 2  (Day 38-44)  :  Rs. 20/day")
    print("  Week 3  (Day 45-51)  :  Rs. 60/day")
    print("  Week 4+ (Day 52+)    :  Rs. 240/day")
    print("  -------------------------------------")
    print("-"*45)


