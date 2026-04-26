from utils import books, issued_books, returned_books
import datetime

def calculate_fine(extra_days):
    fine = 0
    for day in range(1, extra_days + 1):
        if day <= 7:
            fine += 10
        elif day <= 14:
            fine += 20
        elif day <= 21:
            fine += 60
        else:
            fine += 240
    return fine

def return_book():
    print("\n" + "-"*45)
    print("RETURN A BOOK")
    print("-"*45)

    id_input = input("Enter Issue ID : ").strip()

    if not id_input.isdigit():
        print("\n[ERROR] Issue ID must be a number.")
        print("-"*45)
        return

    issue_id = int(id_input)
        
    if issue_id not in issued_books:
        # Maybe already returned - checking returned_books
        if issue_id in returned_books:
            print(f"\n[INFO] This book was already returned on {returned_books[issue_id]['return_date']}.")
        else:
            print(f"\n[ERROR] No record found with Issue ID {issue_id}.")
        print("-"*45)
        return
    
    record = issued_books[issue_id]
    due_date = datetime.date.fromisoformat(record["due_date"])
    today = datetime.date.today()
    extra_days = (today - due_date).days
    fine       = calculate_fine(extra_days) if extra_days > 0 else 0
    if extra_days > 0:
        fine = calculate_fine(extra_days)

    else:
        fine = 0
    
    # Adding to Returned books
    returned_books[issue_id] = {
        "student_name" : record["student_name"],
        "book"         : record["book"],
        "issue_date"   : record["issue_date"],
        "due_date"     : record["due_date"],
        "return_date"  : str(today),
        "fine"         : fine
    }

    # Removing from issued_books
    del issued_books[issue_id]
    # Adding book back to stock
    books[record["book"]] = books.get(record["book"], 0) + 1

    print("\n" + "-"*45)
    print("RETURN SUMMARY")
    print("-"*45)
    print(f"  Issue ID     : {issue_id}")
    print(f"  Book         : {record['book']}")
    print(f"  Student      : {record['student_name']}")
    print(f"  Issue Date   : {record['issue_date']}")
    print(f"  Due Date     : {record['due_date']}")
    print(f"  Returned On  : {today}")

    if fine == 0:
        print(f"\n  [GREAT!] Returned on time. No fine applied.")
    else:
        print(f"\n  [LATE]   {extra_days} day(s) overdue.")
        print(f"  Fine     : Rs. {fine}/-")
        print("  Please pay fine at the library counter.")

    print("-"*45)



  