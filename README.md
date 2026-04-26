# 📚 Library Management System
 
A simple command-line based Library Management System built in Python.
 
---
 
## Features
 
- Add new books or restock existing ones
- View all available books with copy counts
- Issue books to students with automatic due date assignment
- Return books with fine calculation for late returns
- View currently issued books and full return history
---
 
## Project Structure
 
```
├── main.py           # Entry point — runs the main menu loop
├── utils.py          # Shared data: books inventory, issued & returned records
├── add_books.py      # Logic for adding books to the library
├── show_books.py     # Displays all available books
├── issue_books.py    # Handles book issuance to students
├── return_books.py   # Handles book returns and fine calculation
└── show_issued.py    # Shows currently issued and returned book history
```
 
---
 
## Getting Started
 
**Requirements:** Python 3.x — no external libraries needed.
 
```bash
python main.py
```
 
---
 
## How to Use
 
On launch, you'll see a menu:
 
```
-------- MAIN MENU --------
1. Add Book
2. Show Available Books
3. Issue Book
4. Return Book
5. Show Issued / Returned Books
6. Exit
```
 
Enter a number (1–6) to navigate.
 
---
 
## Fine Structure
 
Books are due **30 days** after the issue date. Late returns are charged as follows:
 
| Period         | Days      | Fine per Day |
|----------------|-----------|--------------|
| Week 1         | Day 31–37 | Rs. 10       |
| Week 2         | Day 38–44 | Rs. 20       |
| Week 3         | Day 45–51 | Rs. 60       |
| Week 4 onwards | Day 52+   | Rs. 240      |
 
---
 
## Notes
 
- All data is stored **in-memory** and resets when the program exits.
- Book names are stored and matched in **uppercase**.
- A student cannot be issued the same book twice simultaneously.