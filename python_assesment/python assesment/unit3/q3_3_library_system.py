# OOP Library Management Capstone
from datetime import date, timedelta


class Book:
    def __init__(self, isbn, title, author):
        if not Book.validate_isbn(isbn):
            raise ValueError("ISBN must be 10 or 13 digits.")
        self.isbn, self.title, self.author, self.available = isbn, title, author, True

    @staticmethod
    def validate_isbn(isbn):
        s = str(isbn).replace("-", "")
        return s.isdigit() and len(s) in (10, 13)

    def __str__(self):
        return f"{self.isbn} | {self.title} by {self.author} | {'Available' if self.available else 'Issued'}"


class Member:
    MAX_BOOKS = 3

    def __init__(self, member_id, name):
        self.member_id, self.name = member_id, name
        self.borrowed = {}       # isbn -> due date
        self.fine = 0.0


class Library:
    default_loan_days = 14
    fine_per_day = 2.0

    def __init__(self):
        self.catalog, self.members, self.log = {}, {}, []

    @classmethod
    def set_loan_days(cls, days):
        cls.default_loan_days = days

    def _log(self, msg):
        self.log.append(f"{date.today()} | {msg}")

    def add_book(self, book):
        self.catalog[book.isbn] = book

    def add_member(self, member):
        self.members[member.member_id] = member

    def search(self, term):
        term = term.lower()
        return [b for b in self.catalog.values() if term in b.title.lower() or term in b.author.lower()]

    def issue(self, member_id, isbn):
        m, b = self.members.get(member_id), self.catalog.get(isbn)
        if not m: raise LookupError("Member not found.")
        if not b: raise LookupError("Book not found.")
        if not b.available: raise RuntimeError("Book is currently unavailable.")
        if len(m.borrowed) >= Member.MAX_BOOKS: raise RuntimeError("Borrowing limit reached.")
        if m.fine > 0: raise RuntimeError(f"Clear pending fine of {m.fine:.2f} first.")
        b.available = False
        m.borrowed[isbn] = date.today() + timedelta(days=self.default_loan_days)
        self._log(f"ISSUED {b.title} to {m.name}")

    def return_book(self, member_id, isbn, return_date=None):
        m = self.members.get(member_id)
        if not m or isbn not in m.borrowed:
            raise LookupError("This member has not borrowed that book.")
        return_date = return_date or date.today()
        late = (return_date - m.borrowed.pop(isbn)).days
        fine = max(late, 0) * self.fine_per_day
        m.fine += fine
        self.catalog[isbn].available = True
        self._log(f"RETURNED {self.catalog[isbn].title} by {m.name} (fine {fine:.2f})")
        return fine


lib = Library()
lib.add_book(Book("1234567890", "Python Crash Course", "Eric Matthes"))
lib.add_book(Book("1234567891", "Automate the Boring Stuff", "Al Sweigart"))
lib.add_book(Book("1234567892", "Fluent Python", "Luciano Ramalho"))
lib.add_member(Member(1, "Asha"))
lib.add_member(Member(2, "Ravi"))

while True:
    print("\n1. List books  2. Search  3. Issue  4. Return  5. Add book  6. Show log  7. Set loan days  0. Exit")
    ch = input("Choice: ").strip()
    try:
        if ch == "1":
            print(*lib.catalog.values(), sep="\n")
        elif ch == "2":
            res = lib.search(input("Title/author: "))
            print(*res, sep="\n") if res else print("No match.")
        elif ch == "3":
            lib.issue(int(input("Member ID: ")), input("ISBN: ").strip())
            print("Book issued.")
        elif ch == "4":
            fine = lib.return_book(int(input("Member ID: ")), input("ISBN: ").strip())
            print(f"Returned. Fine: {fine:.2f}")
        elif ch == "5":
            lib.add_book(Book(input("ISBN: ").strip(), input("Title: "), input("Author: ")))
        elif ch == "6":
            print(*lib.log, sep="\n") if lib.log else print("No transactions.")
        elif ch == "7":
            Library.set_loan_days(int(input("Days: ")))
        elif ch == "0":
            break
        else:
            print("Invalid choice.")
    except (ValueError, LookupError, RuntimeError) as e:
        print("Error:", e)
