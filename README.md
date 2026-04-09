# library-book-management-system

# ------------- Objective -------------
The main objective of this Library Management System is to develop a user-friendly desktop application 
that efficiently manages library operations such as book storage, member registration, book issuing, and 
returning using a database-driven approach.

It aims to:
- Automate manual library tasks
- Maintain accurate records of books and members
- Track book transactions (issue/return)
- Provide quick search functionality for books
  
# ------------- Features -------------

# 1. Book Management
- Add new books with ISBN, title, author, and number of copies
- Prevent duplicate entries using ISBN as a primary key

# 2. Member Registration
- Register new members with unique Member ID and name
- Uses object-oriented concepts (StudentMember class)

# 3. Book Issue System
- Issue books to registered members
- Automatically records:
   - Issue date
   - Due date (14 days from issue)
   - Reduces available book copies after issuing

# 4. Book Return System
- Allows returning issued books
- Automatically:
   - Updates return date
   - Calculates fine (₹5 per day after due date)
   - Increases available book copies

# 5. Search Functionality
- Search books by title
- Displays results in a list format

# 6. Database Integration
- Uses SQLite database
- Maintains three tables:
   - Books
   - Members
   - Transactions

# 7. Graphical User Interface (GUI)
- Built using Tkinter
- Tab-based interface for:
   - Add Book
   - Register Member
   - Issue Book
   - Return Book
   - Search Books
     
# 8. Error Handling
- Handles invalid inputs and duplicate entries
- Displays user-friendly messages using message boxes 

# ------------- Problem Statement -------------

Traditional library systems often rely on manual record-keeping, which is time-consuming, error-prone, 
and inefficient for managing large volumes of books and users. Tracking issued books, calculating fines, 
and maintaining records manually can lead to data inconsistency and operational delays.

- This project addresses these challenges by providing a computerized Library Management System that:
   - Automates book and member management
   - Ensures accurate and real-time tracking of transactions
   - Reduces human errors
   - Improves efficiency and accessibility of library operations













