import tkinter as tk
from tkinter import ttk, messagebox
import sqlite3
from datetime import datetime, timedelta

# ---------------- DATABASE ----------------
conn = sqlite3.connect("library.db")
cursor = conn.cursor()

cursor.execute("""CREATE TABLE IF NOT EXISTS books(
isbn TEXT PRIMARY KEY,
title TEXT,
author TEXT,
copies INTEGER)""")

cursor.execute("""CREATE TABLE IF NOT EXISTS members(
member_id TEXT PRIMARY KEY,
name TEXT)""")

cursor.execute("""CREATE TABLE IF NOT EXISTS transactions(
trans_id INTEGER PRIMARY KEY AUTOINCREMENT,
isbn TEXT,
member_id TEXT,
issue_date TEXT,
due_date TEXT,
return_date TEXT)""")

conn.commit()

# ---------------- CLASSES ----------------
class Book:
    def __init__(self, isbn, title, author, copies):
        self.isbn = isbn
        self.title = title
        self.author = author
        self.copies = copies


class Member:
    def __init__(self, member_id, name):
        self.member_id = member_id
        self.name = name


class StudentMember(Member):
    def __init__(self, member_id, name):
        super().__init__(member_id, name)


class Transaction:
    def __init__(self, isbn, member_id):
        self.isbn = isbn
        self.member_id = member_id
        self.issue_date = datetime.now()
        self.due_date = self.issue_date + timedelta(days=14)


# ---------------- FUNCTIONS ----------------
def add_book():
    try:
        book = Book(isbn_var.get(), title_var.get(),
                    author_var.get(), int(copies_var.get()))

        cursor.execute("INSERT INTO books VALUES(?,?,?,?)",
                       (book.isbn, book.title, book.author, book.copies))
        conn.commit()
        messagebox.showinfo("Success", "Book Added")
    except:
        messagebox.showerror("Error", "Book already exists / Invalid input")


def register_member():
    try:
        member = StudentMember(member_id_var.get(), name_var.get())

        cursor.execute("INSERT INTO members VALUES(?,?)",
                       (member.member_id, member.name))
        conn.commit()
        messagebox.showinfo("Success", "Member Registered")
    except:
        messagebox.showerror("Error", "Member ID already exists")


def issue_book():
    isbn = issue_isbn_var.get()
    member_id = issue_member_var.get()

    cursor.execute("SELECT copies FROM books WHERE isbn=?", (isbn,))
    result = cursor.fetchone()

    try:
        if result and result[0] > 0:
            # Use user input dates
            issue_date = datetime.fromisoformat(issue_date_var.get())
            due_date = datetime.fromisoformat(due_date_var.get())

            cursor.execute("""INSERT INTO transactions
            (isbn,member_id,issue_date,due_date)
            VALUES(?,?,?,?)""",
                           (isbn, member_id, issue_date, due_date))

            cursor.execute("UPDATE books SET copies=copies-1 WHERE isbn=?", (isbn,))
            conn.commit()

            messagebox.showinfo("Success", "Book Issued")
        else:
            raise Exception("Book not available")

    except Exception as e:
        messagebox.showerror("Error", str(e))


def return_book():
    member_id = return_member_var.get()
    isbn = return_isbn_var.get()

    cursor.execute("""SELECT trans_id, due_date FROM transactions
                      WHERE member_id=? AND isbn=? AND return_date IS NULL""",
                   (member_id, isbn))

    data = cursor.fetchone()

    if not data:
        messagebox.showerror("Error", "No active record found")
        return

    trans_id, due_date = data
    due_date = datetime.fromisoformat(due_date)

    # Use user input return date
    return_date = datetime.fromisoformat(return_date_var.get())

    fine = 0
    if return_date > due_date:
        fine = (return_date - due_date).days * 10

    cursor.execute("""UPDATE transactions
                      SET return_date=?
                      WHERE trans_id=?""",
                   (return_date, trans_id))

    cursor.execute("UPDATE books SET copies=copies+1 WHERE isbn=?", (isbn,))
    conn.commit()

    messagebox.showinfo("Returned", f"Book Returned\nFine: ₹{fine}")


def search_book():
    listbox.delete(0, tk.END)

    cursor.execute("SELECT * FROM books WHERE title LIKE ?",
                   ('%' + search_var.get() + '%',))

    for row in cursor.fetchall():
        listbox.insert(tk.END, row)


# ---------------- GUI ----------------
root = tk.Tk()
root.title("Library Management System")
root.geometry("650x450")

# STYLE (LIGHT BLUE TAB)
style = ttk.Style()
style.theme_use("default")

style.configure("TNotebook.Tab", padding=[10, 5], font=("Arial", 10))
style.map("TNotebook.Tab",
          background=[("selected", "#ADD8E6")],
          foreground=[("selected", "black")])

title = tk.Label(root, text="Library Book Management System",
                 font=("Arial", 16, "bold"))
title.pack(pady=10)

notebook = ttk.Notebook(root)
notebook.pack(expand=True, fill="both")

# VARIABLES
isbn_var = tk.StringVar()
title_var = tk.StringVar()
author_var = tk.StringVar()
copies_var = tk.StringVar()

member_id_var = tk.StringVar()
name_var = tk.StringVar()

issue_isbn_var = tk.StringVar()
issue_member_var = tk.StringVar()

return_member_var = tk.StringVar()
return_isbn_var = tk.StringVar()

search_var = tk.StringVar()

# ---------- ADD BOOK ----------
tab1 = ttk.Frame(notebook)
notebook.add(tab1, text="Add Book")
frame1 = ttk.Frame(tab1, padding=20)
frame1.pack()

ttk.Label(frame1, text="ISBN").grid(row=0, column=0, pady=8)
ttk.Entry(frame1, textvariable=isbn_var).grid(row=0, column=1, pady=8)

ttk.Label(frame1, text="Title").grid(row=1, column=0, pady=8)
ttk.Entry(frame1, textvariable=title_var).grid(row=1, column=1, pady=8)

ttk.Label(frame1, text="Author").grid(row=2, column=0, pady=8)
ttk.Entry(frame1, textvariable=author_var).grid(row=2, column=1, pady=8)

ttk.Label(frame1, text="Copies").grid(row=3, column=0, pady=8)
ttk.Entry(frame1, textvariable=copies_var).grid(row=3, column=1, pady=8)

ttk.Button(frame1, text="Add Book", command=add_book)\
.grid(row=4, columnspan=2, pady=12)

# ---------- REGISTER MEMBER ----------
tab2 = ttk.Frame(notebook)
notebook.add(tab2, text="Register Member")
frame2 = ttk.Frame(tab2, padding=20)
frame2.pack()

ttk.Label(frame2, text="Member ID").grid(row=0, column=0, pady=8)
ttk.Entry(frame2, textvariable=member_id_var).grid(row=0, column=1, pady=8)

ttk.Label(frame2, text="Name").grid(row=1, column=0, pady=8)
ttk.Entry(frame2, textvariable=name_var).grid(row=1, column=1, pady=8)

ttk.Button(frame2, text="Register", command=register_member)\
.grid(row=2, columnspan=2, pady=12)

# ---------- ISSUE ----------
tab3 = ttk.Frame(notebook)
notebook.add(tab3, text="Issue Book")
frame3 = ttk.Frame(tab3, padding=20)
frame3.pack()

ttk.Label(frame3, text="ISBN").grid(row=0, column=0, pady=8)
ttk.Entry(frame3, textvariable=issue_isbn_var).grid(row=0, column=1, pady=8)

ttk.Label(frame3, text="Member ID").grid(row=1, column=0, pady=8)
ttk.Entry(frame3, textvariable=issue_member_var).grid(row=1, column=1, pady=8)

issue_date_var = tk.StringVar()
due_date_var = tk.StringVar()

ttk.Label(frame3, text="Issue Date (YYYY-MM-DD)").grid(row=2, column=0, pady=8)
ttk.Entry(frame3, textvariable=issue_date_var).grid(row=2, column=1, pady=8)

ttk.Label(frame3, text="Due Date (YYYY-MM-DD)").grid(row=3, column=0, pady=8)
ttk.Entry(frame3, textvariable=due_date_var).grid(row=3, column=1, pady=8)

ttk.Button(frame3, text="Issue Book", command=issue_book)\
.grid(row=4, columnspan=2, pady=12)

# ---------- RETURN ----------
tab4 = ttk.Frame(notebook)
notebook.add(tab4, text="Return Book")
frame4 = ttk.Frame(tab4, padding=20)
frame4.pack()

ttk.Label(frame4, text="Member ID").grid(row=0, column=0, pady=8)
ttk.Entry(frame4, textvariable=return_member_var).grid(row=0, column=1, pady=8)

ttk.Label(frame4, text="ISBN").grid(row=1, column=0, pady=8)
ttk.Entry(frame4, textvariable=return_isbn_var).grid(row=1, column=1, pady=8)

return_date_var = tk.StringVar()

ttk.Label(frame4, text="Return Date (YYYY-MM-DD)").grid(row=2, column=0, pady=8)
ttk.Entry(frame4, textvariable=return_date_var).grid(row=2, column=1, pady=8)

ttk.Button(frame4, text="Return Book", command=return_book)\
.grid(row=3, columnspan=2, pady=12)

# ---------- SEARCH ----------
tab5 = ttk.Frame(notebook)
notebook.add(tab5, text="Search Books")
frame5 = ttk.Frame(tab5, padding=20)
frame5.pack()

ttk.Entry(frame5, textvariable=search_var, width=30)\
.grid(row=0, column=0, pady=8)

ttk.Button(frame5, text="Search", command=search_book)\
.grid(row=0, column=1, pady=8)

listbox = tk.Listbox(frame5, width=60)
listbox.grid(row=1, columnspan=2, pady=10)

root.mainloop()