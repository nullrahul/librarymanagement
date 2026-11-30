"""
================================================================================
                    LIBRARY MANAGEMENT SYSTEM
              Class 12 Computer Science / IP Project
================================================================================
"""

import sys
if hasattr(sys.stdout, "reconfigure"):
    sys.stdout.reconfigure(encoding="utf-8")

from datetime import datetime, date
from database import connect_database


def add_book():
    """Add a new book title to the catalog."""
    print("\n" + "="*50)
    print("             ADD NEW BOOK TO CATALOG")
    print("="*50)

    title = input("Enter Book Title: ").strip()
    if not title:
        print("Error: Book title cannot be empty.")
        return

    author = input("Enter Author Name: ").strip()
    
    print("\nCommon Categories:")
    print(" [1] Computer Science   [2] Physics         [3] Mathematics")
    print(" [4] Biography          [5] History         [6] Fiction / Literature")
    cat_choice = input("Select Category (1-6 or type custom): ").strip()
    categories = {
        "1": "Computer Science",
        "2": "Physics",
        "3": "Mathematics",
        "4": "Biography",
        "5": "History",
        "6": "Fiction"
    }
    category = categories.get(cat_choice, cat_choice if cat_choice else "General")

    isbn = input("Enter ISBN (optional, e.g. 978-8177000): ").strip()

    try:
        copies = int(input("Enter Total Copies to Add: "))
        if copies <= 0:
            print("Error: Copies must be at least 1.")
            return
    except ValueError:
        print("Error: Please enter a valid number.")
        return

    con = connect_database()
    if not con:
        return

    try:
        cursor = con.cursor()
        sql = """
        INSERT INTO books (title, author, category, isbn, copies_available, total_copies)
        VALUES (%s, %s, %s, %s, %s, %s)
        """
        cursor.execute(sql, (title, author, category, isbn, copies, copies))
        book_id = cursor.lastrowid
        con.commit()

        print("\n" + "*"*50)
        print("  BOOK ADDED TO CATALOG SUCCESSFULLY!")
        print(f"  Accession / Book ID : {book_id}")
        print(f"  Title               : {title}")
        print(f"  Author              : {author}")
        print(f"  Category            : {category}")
        print(f"  Copies Added        : {copies}")
        print("*"*50)
    except Exception as err:
        con.rollback()
        print("Failed to add book:", err)
    finally:
        con.close()


def issue_book():
    """Issue a book copy to a library member."""
    print("\n" + "="*50)
    print("               ISSUE BOOK TO MEMBER")
    print("="*50)

    try:
        book_id = int(input("Enter Book ID to Issue: "))
    except ValueError:
        print("Error: Invalid Book ID.")
        return

    member_name = input("Enter Member Full Name: ").strip()
    if not member_name:
        print("Error: Member name is required.")
        return

    member_phone = input("Enter Member Phone Number: ").strip()

    con = connect_database()
    if not con:
        return

    try:
        cursor = con.cursor()
        cursor.execute("SELECT title, author, copies_available FROM books WHERE book_id = %s", (book_id,))
        row = cursor.fetchone()

        if not row:
            print(f"Error: Book #{book_id} not found in catalog.")
            return

        title, author, copies_available = row

        if copies_available <= 0:
            print(f"\nSorry, all copies of '{title}' are currently issued out.")
            return

        # Insert issue record
        cursor.execute("""
            INSERT INTO issue_records (book_id, member_name, member_phone, issue_date, status, fine_amount)
            VALUES (%s, %s, %s, CURRENT_DATE, 'Issued', 0.00)
        """, (book_id, member_name, member_phone))
        issue_id = cursor.lastrowid

        # Decrement available copies
        cursor.execute("UPDATE books SET copies_available = copies_available - 1 WHERE book_id = %s", (book_id,))

        con.commit()
        print("\n" + "-"*50)
        print("BOOK ISSUED SUCCESSFULLY!")
        print(f"Issue Transaction ID : {issue_id}")
        print(f"Book Title           : {title}")
        print(f"Issued To Member     : {member_name}")
        print(f"Issue Date           : {date.today()}")
        print(f"Due Date (14 Days)   : Allowed for 14 days without fine")
        print(f"Remaining Copies     : {copies_available - 1}")
        print("-"*50)
    except Exception as err:
        con.rollback()
        print("Failed to issue book:", err)
    finally:
        con.close()


def return_book():
    """Process return of an issued book and calculate late fine if applicable."""
    print("\n" + "="*50)
    print("               RETURN ISSUED BOOK")
    print("="*50)

    try:
        issue_id = int(input("Enter Issue Transaction ID: "))
    except ValueError:
        print("Error: Invalid Issue ID.")
        return

    con = connect_database()
    if not con:
        return

    try:
        cursor = con.cursor()
        cursor.execute("""
            SELECT i.issue_id, i.book_id, b.title, i.member_name, i.issue_date, i.status 
            FROM issue_records i
            JOIN books b ON i.book_id = b.book_id
            WHERE i.issue_id = %s
        """, (issue_id,))
        row = cursor.fetchone()

        if not row:
            print(f"Error: Issue record #{issue_id} not found.")
            return

        _, book_id, title, member_name, issue_date_val, status = row

        if status == 'Returned':
            print(f"Notice: This book was already marked as Returned.")
            return

        # Calculate overdue fine (₹2 per day after 14 days borrowing limit)
        today = date.today()
        if isinstance(issue_date_val, datetime):
            issue_d = issue_date_val.date()
        else:
            issue_d = issue_date_val

        days_kept = (today - issue_d).days
        fine = 0.0
        if days_kept > 14:
            fine = float((days_kept - 14) * 2)

        # Update record
        cursor.execute("""
            UPDATE issue_records 
            SET return_date = CURRENT_DATE, status = 'Returned', fine_amount = %s 
            WHERE issue_id = %s
        """, (fine, issue_id))

        # Increment available copies
        cursor.execute("UPDATE books SET copies_available = copies_available + 1 WHERE book_id = %s", (book_id,))

        con.commit()
        print("\n" + "-"*50)
        print("BOOK RETURN PROCESSED SUCCESSFULLY!")
        print(f"Book Title         : {title}")
        print(f"Returned By Member : {member_name}")
        print(f"Total Days Kept    : {days_kept} days")
        print(f"Late Fine Charged  : ₹{fine:,.2f}")
        print(f"Return Status      : Confirmed (Returned)")
        print("-"*50)
    except Exception as err:
        con.rollback()
        print("Failed to process return:", err)
    finally:
        con.close()


def search_books():
    """Search library catalog by title, author, or category keyword."""
    print("\n" + "="*50)
    print("             SEARCH BOOK CATALOG")
    print("="*50)
    query = input("Enter search keyword (Title / Author / Category): ").strip()

    con = connect_database()
    if not con:
        return

    try:
        cursor = con.cursor()
        cursor.execute("""
            SELECT book_id, title, author, category, copies_available, total_copies 
            FROM books 
            WHERE title LIKE %s OR author LIKE %s OR category LIKE %s
        """, (f"%{query}%", f"%{query}%", f"%{query}%"))
        rows = cursor.fetchall()

        if not rows:
            print(f"No books found matching '{query}'.")
            return

        print(f"\n{'ID':<6}{'Title':<32}{'Author':<20}{'Category':<18}{'Available':<10}")
        print("-" * 86)
        for r in rows:
            avail = f"{r[4]}/{r[5]}"
            print(f"{r[0]:<6}{r[1]:<32}{r[2]:<20}{r[3]:<18}{avail:<10}")
        print("-" * 86)
    except Exception as err:
        print("Search error:", err)
    finally:
        con.close()


def view_issued_books():
    """Display all books currently issued out to members."""
    print("\n" + "="*85)
    print("                      CURRENTLY ISSUED BOOKS")
    print("="*85)

    con = connect_database()
    if not con:
        return

    try:
        cursor = con.cursor()
        cursor.execute("""
            SELECT i.issue_id, b.title, i.member_name, i.member_phone, i.issue_date 
            FROM issue_records i
            JOIN books b ON i.book_id = b.book_id
            WHERE i.status = 'Issued'
            ORDER BY i.issue_date ASC
        """)
        rows = cursor.fetchall()

        if not rows:
            print("No books are currently issued out. All catalog copies are on shelf!")
            return

        print(f"{'Issue ID':<10}{'Book Title':<30}{'Borrower Name':<20}{'Phone':<14}{'Issue Date':<12}")
        print("-" * 86)
        for r in rows:
            print(f"{r[0]:<10}{r[1]:<30}{r[2]:<20}{r[3]:<14}{str(r[4]):<12}")
        print("-" * 86)
        print(f"Total Currently Issued Copies: {len(rows)}")
        print("=" * 86)
    except Exception as err:
        print("Error displaying issued books:", err)
    finally:
        con.close()


def display_catalog():
    """Display complete book catalog table."""
    print("\n" + "="*88)
    print("                             LIBRARY BOOK CATALOG")
    print("="*88)

    con = connect_database()
    if not con:
        return

    try:
        cursor = con.cursor()
        cursor.execute("""
            SELECT book_id, title, author, category, copies_available, total_copies 
            FROM books 
            ORDER BY category, title
        """)
        rows = cursor.fetchall()

        if not rows:
            print("The library catalog is currently empty.")
            return

        print(f"{'ID':<6}{'Book Title':<34}{'Author':<20}{'Category':<18}{'Copies (Avail/Total)'}")
        print("-" * 88)
        total_physical = 0
        total_avail = 0
        for r in rows:
            total_avail += r[4]
            total_physical += r[5]
            stock = f"{r[4]} / {r[5]}"
            print(f"{r[0]:<6}{r[1]:<34}{r[2]:<20}{r[3]:<18}{stock:<15}")
        print("-" * 88)
        print(f"Total Titles: {len(rows)} | Total Physical Books: {total_physical} | Available: {total_avail}")
        print("=" * 88)
    except Exception as err:
        print("Catalog listing error:", err)
    finally:
        con.close()


def library_statistics():
    """Display circulation statistics and total fines collected."""
    print("\n" + "="*60)
    print("              LIBRARY CIRCULATION STATISTICS")
    print("="*60)

    con = connect_database()
    if not con:
        return

    try:
        cursor = con.cursor()
        cursor.execute("SELECT COUNT(*), SUM(total_copies), SUM(copies_available) FROM books;")
        b_stats = cursor.fetchone()

        cursor.execute("SELECT COUNT(*) FROM issue_records;")
        total_circ = cursor.fetchone()[0]

        cursor.execute("SELECT COUNT(*) FROM issue_records WHERE status = 'Issued';")
        curr_issued = cursor.fetchone()[0]

        cursor.execute("SELECT SUM(fine_amount) FROM issue_records;")
        fines_sum = cursor.fetchone()[0]
        total_fines = float(fines_sum) if fines_sum else 0.0

        print(f"Total Book Titles in Catalog : {b_stats[0]}")
        print(f"Total Physical Volumes       : {b_stats[1]}")
        print(f"Volumes Currently on Shelf   : {b_stats[2]}")
        print(f"Lifetime Circulation Events  : {total_circ}")
        print(f"Books Currently Borrowed     : {curr_issued}")
        print(f"Total Overdue Fines Collected: ₹{total_fines:,.2f}")
        print("=" * 60)
    except Exception as err:
        print("Statistics error:", err)
    finally:
        con.close()


def main_menu():
    """Main application loop."""
    while True:
        print("\n" + "="*55)
        print("        DELHI PUBLIC LIBRARY - MANAGEMENT SYSTEM")
        print("              CBSE Class 12 CS / IP Project")
        print("="*55)
        print("  [1] Add New Book to Catalog")
        print("  [2] Issue Book to Member")
        print("  [3] Return Issued Book (with Fine check)")
        print("  [4] Search Book Catalog")
        print("  [5] View Currently Issued Books")
        print("  [6] Display Complete Catalog")
        print("  [7] Library Circulation Statistics & Fines")
        print("  [8] Exit")
        print("="*55)

        choice = input("Enter your choice (1-8): ").strip()

        if choice == '1':
            add_book()
        elif choice == '2':
            issue_book()
        elif choice == '3':
            return_book()
        elif choice == '4':
            search_books()
        elif choice == '5':
            view_issued_books()
        elif choice == '6':
            display_catalog()
        elif choice == '7':
            library_statistics()
        elif choice == '8':
            print("\nThank you for using Library Management System. Goodbye!\n")
            sys.exit(0)
        else:
            print("Invalid choice! Please select an option from 1 to 8.")


if __name__ == "__main__":
    main_menu()
