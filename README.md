# Library Management System - Class 12 CS / IP Project

A complete, CBSE Class 12 compliant Computer Science / Informatics Practices project based on a field study of a public library system (**Delhi Public Library**). It models book cataloging, circulation (issue/return), stock tracking, and overdue fine management using **Python** and **MySQL**.

---

## 🪟 Quick Start for Windows

### Prerequisites (Install Once)
1. **Python 3.8+** from [python.org](https://www.python.org/downloads/) — check **"Add python.exe to PATH"** during setup.
2. **MySQL Server** running on `localhost:3306`.

### Run in 1 Click
Double-click **`start.bat`**.  
On the first run, it will automatically:
1. Install `mysql-connector-python`
2. Ask for your local MySQL `root` password once (saved locally in `db_config.json`)
3. Create the `library_management` database, tables, and 10 sample books + 15 issue records
4. Launch the interactive menu!

---

## 📁 Directory Structure

```
LibraryManagement/
├── PROJECT_REPORT.md         # Full CBSE Class 12 Project Documentation (Print-Ready)
├── README.md                 # Project guide & instructions
├── library_management.sql    # Complete SQL script (DDL, DML, and 7+ viva queries)
├── database.py               # MySQL connection module
├── setup_db.py               # Automatic database & sample data initializer
├── test_connection.py        # Connection verification test script
├── main.py                   # Interactive menu-driven CLI application
├── requirements.txt          # Python dependencies
└── start.bat                 # Windows 1-click launcher
```

---

## 🚀 Manual Run (macOS / Linux / Terminal)

```bash
# 1. Install dependency (if not already installed)
pip install -r requirements.txt

# 2. Create database & load sample data
python setup_db.py

# 3. Launch application
python main.py
```

### Features Available:
1. **Add New Book to Catalog:** Add new titles, authors, categories, ISBNs, and quantities.
2. **Issue Book to Member:** Check available stock, decrement shelf copies, and issue for 14 days.
3. **Return Issued Book:** Mark return, increment shelf stock, and calculate overdue fine (₹2/day after 14 days).
4. **Search Book Catalog:** Search titles, authors, or categories via keyword matching (`LIKE`).
5. **View Currently Issued Books:** Roster of all checked-out books with borrower details.
6. **Display Complete Catalog:** Formatted table with total copies, shelf copies, and authors.
7. **Library Circulation Statistics & Fines:** Overview of total titles, volumes, active loans, and fine revenues.
8. **Exit.**
