# show_issued.py
from utils import issued_books, returned_books
import datetime

def show_issued():

    # Currently Issued Books
    print("\n" + "-"*45)
    print("CURRENTLY ISSUED BOOKS")
    print("-"*45)

    if len(issued_books) == 0:
        print("  No books are currently issued.")
    else:
        for issue_id, record in issued_books.items():
            due_date  = datetime.date.fromisoformat(record["due_date"])
            today     = datetime.date.today()
            extra     = (today - due_date).days

            if extra > 0:
                status = f"OVERDUE by {extra} day(s)"
            else:
                status = f"{abs(extra)} day(s) left"

            print(f"\nIssue ID     : {issue_id}")
            print(f"Student      : {record['student_name']}")
            print(f"Book         : {record['book']}")
            print(f"Issue Date   : {record['issue_date']}")
            print(f"Due Date     : {record['due_date']}")
            print(f"Status       : {status}")
            print("\n" + "-"*40)

    #Returned Books History
    print("\n" + "-"*45)
    print("RETURNED BOOKS HISTORY")
    print("-"*45)

    if len(returned_books) == 0:
        print("No return history yet.")
    else:
        for issue_id, record in returned_books.items():
            if record["fine"] > 0:
                fine = f"Rs. {record['fine']}/-"
            else:
                fine = "No Fine"

            print(f"\nIssue ID     : {issue_id}")
            print(f"Student      : {record['student_name']}")
            print(f"Book         : {record['book']}")
            print(f"Issue Date   : {record['issue_date']}")
            print(f"Due Date     : {record['due_date']}")
            print(f"Returned On  : {record['return_date']}")
            print(f"Fine         : {fine}")
            print("\n" + "-"*40)

    print("-"*45)