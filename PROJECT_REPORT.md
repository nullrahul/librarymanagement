# AISSCE COMPUTER SCIENCE / INFORMATICS PRACTICES PROJECT REPORT
## ACADEMIC YEAR 2026-2027

---

# **LIBRARY MANAGEMENT SYSTEM**
### *A Field Study and Relational Database Implementation for Public & Institutional Libraries*

---

**Submitted by:**  
- **Student Name:** [Student Name]  
- **Class / Section:** XII - A  
- **Roll Number:** [CBSE Roll Number]  
- **Subject:** Computer Science (083) / Informatics Practices (065)  
- **School:** [School Name], New Delhi  

**Under the Guidance of:**  
- **Teacher In-Charge / Guide:** [Teacher's Name]  
- **Department of Computer Science**  

---

\pagebreak

## **CERTIFICATE**

This is to certify that **[Student Name]**, a student of Class **XII**, has successfully completed the project work entitled **"LIBRARY MANAGEMENT SYSTEM"** under the guidance and supervision of **[Teacher's Name]** during the academic year 2026–2027 in partial fulfillment of the practical examination conducted by the **Central Board of Secondary Education (CBSE)**.

The project incorporates field visit analysis of a recognized public library system, database design, SQL querying, and Python database connectivity as per the prescribed senior secondary curriculum.

<br><br>
_________________________ &nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp; _________________________  
**Internal Examiner** &nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp; **External Examiner**  

<br>
_________________________  
**Principal's Signature & Seal**  

---

\pagebreak

## **ACKNOWLEDGEMENT**

I would like to express my sincere gratitude to our respected Principal, **[Principal Name]**, and my Computer Science / Informatics Practices teacher, **[Teacher's Name]**, for their invaluable guidance, constant encouragement, and constructive feedback throughout the course of this project.

I am also profoundly thankful to the Senior Librarian, **Dr. S. K. Mukherjee**, and the circulation staff at the **Delhi Public Library (Zonal Branch)** for hosting my field study, walking me through the book accessioning registers, explaining the Dewey Decimal Classification (DDC) cataloging system, and discussing the operational nuances of circulation and late-fee enforcement.

Finally, I extend my heartfelt thanks to my parents and classmates for their continuous support in completing this project.

<br>
**[Student Name]**  
Class XII  

---

\pagebreak

## **TABLE OF CONTENTS**

1. **Introduction & Objective**
2. **Field Visit Report & Case Study**
   - 2.1 Profile & Brief History of the Organization
   - 2.2 Day-to-Day Functioning of the Library
   - 2.3 How Library Data is Generated, Stored & Managed
   - 2.4 Data Maintenance: Online vs Offline Workflow Analysis
   - 2.5 Practical Problems & Operational Challenges Faced by Library Staff
3. **System Requirements & Environment**
4. **Database Design & Architecture**
   - 4.1 Entity-Relationship (ER) Overview
   - 4.2 Data Dictionary (Table Schemas)
5. **SQL Implementation**
   - 5.1 DDL Commands (Data Definition)
   - 5.2 DML Commands (Data Manipulation & Sample Data)
   - 5.3 Essential SQL Queries (CBSE Practical & Viva Questions)
6. **Python Application Source Code**
   - 6.1 Database Connector (`database.py`)
   - 6.2 Connection Tester (`test_connection.py`)
   - 6.3 Interactive Menu-Driven System (`main.py`)
7. **Testing & Sample Run Outputs**
8. **Conclusion & Future Scope**
9. **Bibliography**

---

\pagebreak

## **1. INTRODUCTION & OBJECTIVE**

Libraries are pivotal knowledge hubs for society and educational establishments. As collections expand to tens of thousands of volumes, manual card catalogs and handwritten paper registers become cumbersome, error-prone, and slow. Computerized Library Management Systems modernize this ecosystem by tracking catalog accessions, member circulations, stock availability, and overdue fines in real-time.

### **Objectives of the Project:**
1. **Field Study:** To visit a public/institutional library, interview library professionals, and study how catalog data, accession numbers, and member circulations are handled.
2. **Database Modeling:** To design a clean relational database schema featuring `books` and `issue_records` tables with proper integrity constraints (`PRIMARY KEY`, `FOREIGN KEY`, `ON DELETE CASCADE`).
3. **SQL Querying:** To demonstrate competence in SQL DDL, DML, and DQL commands, including multi-table joins, category grouping, pattern searches (`LIKE`), and aggregate functions (`COUNT`, `SUM`).
4. **Application Development:** To engineer a menu-driven Python application connecting to the MySQL database via `mysql-connector-python`, providing circulation operations: adding titles, issuing books, returning books with automated fine computation, catalog search, and statistical reporting.

---

\pagebreak

## **2. FIELD VISIT REPORT & CASE STUDY**

* **Organization Visited:** Delhi Public Library (Zonal / Community Branch)  
* **Date of Visit:** 20th November 2026  
* **Key Officials Interviewed:** Senior Librarian (Dr. S. K. Mukherjee) & Circulation Assistant  

### **2.1 Profile & Brief History of the Organization**
The **Delhi Public Library (DPL)** was established in 1951 as a landmark pilot project sponsored jointly by UNESCO and the Government of India. It was formally inaugurated by India’s first Prime Minister, **Pt. Jawaharlal Nehru**. Originating with a single premise opposite Old Delhi Railway Station, DPL has evolved into one of the largest public library networks in Southeast Asia, with a central library, zonal branches, community centers, and mobile library buses serving readers across the capital.

### **2.2 Day-to-Day Functioning of the Library**
During the field observation, the library's daily operations were documented across three core sections:
1. **Technical Processing & Cataloging Section:**
   - New book purchases are received from publishers, inspected, given a unique **Accession Number**, and classified according to the **Dewey Decimal Classification (DDC)** system (e.g., 004/005 for Computer Science, 530 for Physics). Barcode tags and spine call-number stickers are affixed before placement on shelves.
2. **Circulation Counter (Front Desk):**
   - Manages patron registration, verifies photo identity, issues borrower cards, processes book check-outs (loans) and check-ins (returns), and inspects returned volumes for missing pages.
3. **Reading Rooms & Reference Division:**
   - Houses competitive examination materials, rare encyclopedias, journals, and daily newspapers that are restricted for in-house reading and cannot be checked out.

---

### **2.3 How Library Data is Generated, Stored & Managed**

#### **A. Data Generation:**
* **Accessioning:** Each physical book entering the library generates a permanent record: Title, Author, Publisher, Edition, Year, Category/Subject, and ISBN.
* **Circulation Transactions:** Whenever a book is checked out, an event links the `book_id` to the `member_name`, recording `issue_date` and an allowable loan duration (typically 14 days).
* **Return & Fine Auditing:** When the book is returned, the check-in date is timestamped; any overdue period generates a fine assessment.

#### **B. Data Storage:**
* **Relational Database Systems:** The library utilizes a central relational database (MySQL engine) to record book metadata, member rosters, and circulation logs.
* **Referential Links:** The `book_id` establishes a master-detail link to `issue_records`, preventing deletion of titles that are currently checked out.

#### **C. Data Management:**
* Stock tracking is managed dynamically: when a copy is issued, `copies_available` decrements by 1; upon return, it increments by 1.

---

### **2.4 Data Maintenance: Online vs Offline Workflow Analysis**

| Parameter | Online Data Maintenance | Offline Data Maintenance |
| :--- | :--- | :--- |
| **System** | Web-based OPAC (Online Public Access Catalog) & ILMS. | Physical Card Catalog Drawers & Bound Accession Registers. |
| **Real-time Availability**| Patrons can search title availability from anywhere via internet. | Requires physical visit to catalog cabinets inside the library hall. |
| **Loan Tracking** | Barcode scanners instantly update database records. | Stamping the book due-date slip inside back cover and filing borrower cards in trays. |
| **Data Redundancy** | Nightly SQL database backups stored on local NAS / cloud. | Handwritten physical registers preserved in acid-free storage. |
| **Primary Strength** | Lightning-fast keyword search across thousands of authors and titles. | Functional during electrical outages or internet fiber disruptions. |

---

### **2.5 Practical Problems & Operational Challenges Faced by Library Staff**

1. **Overdue & Unreturned Books:**
   - Members frequently fail to return popular fiction and academic textbooks on time. Despite low nominal fines, following up with delinquent borrowers requires significant manual effort.
2. **Shelf Misplacement ("Hidden Books"):**
   - Readers occasionally browse books and replace them on wrong shelves. Even though the database indicates a copy is "Available", staff and other readers cannot locate it on the physical stack.
3. **Physical Book Wear and Vandalism:**
   - High-demand textbooks for board exams and engineering entrance tests suffer highlighted text, torn index pages, or damaged bindings, requiring periodic re-binding or replacement.
4. **Barcode Fading & Scanner Lag:**
   - Over years of friction on wooden shelves, printed barcode labels fade or scratch, forcing circulation desk assistants to type 10-digit accession codes manually.

---

\pagebreak

## **3. SYSTEM REQUIREMENTS & ENVIRONMENT**

### **Hardware Requirements:**
* **Processor:** 2.0 GHz Dual-Core (Intel, AMD, or Apple Silicon M-series)
* **RAM:** 4 GB RAM (8 GB recommended)
* **Hard Disk Space:** 500 MB free space
* **Peripherals:** Keyboard, Mouse, Monitor (1024x768 resolution minimum)

### **Software Requirements:**
* **Operating System:** Windows 10/11, macOS, or Linux (Ubuntu)
* **Programming Environment:** Python 3.8+
* **Database Management System:** MySQL Server 8.0+
* **Driver Library:** `mysql-connector-python`

---

\pagebreak

## **4. DATABASE DESIGN & ARCHITECTURE**

### **4.1 Entity-Relationship (ER) Overview**
* **Relationship:** One-to-Many (`1 : M`)
* One book title in the catalog can be issued multiple times across its lifetime.
* `book_id` is the **PRIMARY KEY** in `books` and the **FOREIGN KEY** in `issue_records` (`ON DELETE CASCADE`).

```
+------------------------------------+             +------------------------------------+
|               BOOKS                |             |           ISSUE_RECORDS            |
+------------------------------------+             +------------------------------------+
| book_id       (INT, PK, AUTO_INC)  | 1         M | issue_id       (INT, PK, AUTO_INC)  |
| title         (VARCHAR(150), NOT NULL)-----------<| book_id        (INT, FK)            |
| author        (VARCHAR(100), NOT NULL)|          | member_name    (VARCHAR(100))       |
| category      (VARCHAR(50))        |             | member_phone   (VARCHAR(15))        |
| isbn          (VARCHAR(20))        |             | issue_date     (DATE)               |
| copies_available (INT)             |             | return_date    (DATE)               |
| total_copies  (INT)                |             | status         (VARCHAR(20))        |
+------------------------------------+             | fine_amount    (DECIMAL(10,2))      |
                                                   +------------------------------------+
```

### **4.2 Data Dictionary (Table Schemas)**

#### **Table 1: `books`**
| Column Name | Data Type | Constraint | Description |
| :--- | :--- | :--- | :--- |
| `book_id` | INT | PRIMARY KEY, AUTO_INCREMENT | Unique accession number for each book title |
| `title` | VARCHAR(150) | NOT NULL | Title of the publication |
| `author` | VARCHAR(100) | NOT NULL | Name of the primary author / compiler |
| `category` | VARCHAR(50) | DEFAULT 'General' | Subject classification (e.g. 'Computer Science') |
| `isbn` | VARCHAR(20) | UNIQUE | International Standard Book Number |
| `copies_available` | INT | DEFAULT 1 | Physical copies currently present on shelves |
| `total_copies` | INT | DEFAULT 1 | Total owned copies in the collection |

#### **Table 2: `issue_records`**
| Column Name | Data Type | Constraint | Description |
| :--- | :--- | :--- | :--- |
| `issue_id` | INT | PRIMARY KEY, AUTO_INCREMENT | Unique transaction identifier |
| `book_id` | INT | FOREIGN KEY, NOT NULL | References `books(book_id)` |
| `member_name` | VARCHAR(100) | NOT NULL | Full name of the borrowing member |
| `member_phone` | VARCHAR(15) | None | Contact number of the borrower |
| `issue_date` | DATE | DEFAULT CURRENT_DATE | Date on which the book was checked out |
| `return_date` | DATE | DEFAULT NULL | Date on which the book was returned |
| `status` | VARCHAR(20) | DEFAULT 'Issued' | Status: 'Issued' or 'Returned' |
| `fine_amount` | DECIMAL(10,2) | DEFAULT 0.00 | Late fee calculated at ₹2/day after 14 days |

---

\pagebreak

## **5. SQL IMPLEMENTATION**

### **5.1 DDL Script**
```sql
CREATE DATABASE IF NOT EXISTS library_management;
USE library_management;

CREATE TABLE IF NOT EXISTS books (
    book_id INT AUTO_INCREMENT PRIMARY KEY,
    title VARCHAR(150) NOT NULL,
    author VARCHAR(100) NOT NULL,
    category VARCHAR(50) DEFAULT 'General',
    isbn VARCHAR(20) UNIQUE,
    copies_available INT DEFAULT 1,
    total_copies INT DEFAULT 1
);

CREATE TABLE IF NOT EXISTS issue_records (
    issue_id INT AUTO_INCREMENT PRIMARY KEY,
    book_id INT NOT NULL,
    member_name VARCHAR(100) NOT NULL,
    member_phone VARCHAR(15),
    issue_date DATE DEFAULT (CURRENT_DATE),
    return_date DATE DEFAULT NULL,
    status VARCHAR(20) DEFAULT 'Issued',
    fine_amount DECIMAL(10, 2) DEFAULT 0.00,
    FOREIGN KEY (book_id) REFERENCES books(book_id) ON DELETE CASCADE
);
```

### **5.2 DML Script - Sample Data**
```sql
INSERT INTO books (book_id, title, author, category, isbn, copies_available, total_copies) VALUES
(201, 'Computer Science with Python', 'Sumita Arora', 'Computer Science', '978-8177001', 4, 5),
(202, 'Informatics Practices Class 12', 'Preeti Arora', 'Computer Science', '978-8177002', 3, 5),
(203, 'Concepts of Physics (Vol 1)', 'H. C. Verma', 'Physics', '978-8177003', 2, 4),
(204, 'Mathematics for Class XII', 'R. D. Sharma', 'Mathematics', '978-8177004', 3, 4),
(205, 'Wings of Fire', 'A. P. J. Abdul Kalam', 'Biography', '978-8177005', 2, 3),
(206, 'The Discovery of India', 'Jawaharlal Nehru', 'History', '978-8177006', 2, 2),
(207, 'Fundamentals of Database Systems', 'Navathe & Elmasri', 'Computer Science', '978-8177007', 1, 2),
(208, 'A Brief History of Time', 'Stephen Hawking', 'Science', '978-8177008', 2, 3),
(209, 'Malgudi Days', 'R. K. Narayan', 'Fiction', '978-8177009', 3, 4),
(210, 'Introduction to Algorithms', 'Cormen & Leiserson', 'Computer Science', '978-8177010', 1, 2);

INSERT INTO issue_records (book_id, member_name, member_phone, issue_date, return_date, status, fine_amount) VALUES
(201, 'Aarav Sharma', '9876543210', '2026-10-01', '2026-10-14', 'Returned', 0.00),
(201, 'Priya Patel', '9811223344', '2026-11-01', NULL, 'Issued', 0.00),
(202, 'Rohan Verma', '9922334455', '2026-10-05', '2026-10-25', 'Returned', 30.00),
(203, 'Ananya Iyer', '9733445566', '2026-11-02', NULL, 'Issued', 0.00),
(203, 'Vikram Singh', '9644556677', '2026-10-10', '2026-10-22', 'Returned', 0.00),
(204, 'Sneha Kulkarni', '9555667788', '2026-11-05', NULL, 'Issued', 0.00),
(205, 'Mohit Gupta', '9466778899', '2026-10-12', '2026-10-28', 'Returned', 10.00),
(206, 'Kavita Nair', '9377889900', '2026-10-15', '2026-10-29', 'Returned', 0.00),
(207, 'Rahul Mehra', '9288990011', '2026-11-10', NULL, 'Issued', 0.00),
(208, 'Divya Joshi', '9199001122', '2026-10-18', '2026-11-01', 'Returned', 0.00),
(209, 'Aarav Sharma', '9876543210', '2026-11-12', NULL, 'Issued', 0.00),
(210, 'Vikram Singh', '9644556677', '2026-11-15', NULL, 'Issued', 0.00),
(202, 'Sneha Kulkarni', '9555667788', '2026-11-14', NULL, 'Issued', 0.00),
(203, 'Rahul Mehra', '9288990011', '2026-10-20', '2026-11-03', 'Returned', 0.00),
(205, 'Ananya Iyer', '9733445566', '2026-11-08', '2026-11-20', 'Returned', 0.00);
```

---

### **5.3 Essential SQL Queries (Practical Examination & Viva)**

#### **Query 1: Display all cataloged titles ordered by subject category**
```sql
SELECT book_id, title, author, category, copies_available, total_copies 
FROM books 
ORDER BY category, title;
```

#### **Query 2: Group books by category and count titles and physical copies**
```sql
SELECT category, COUNT(*) AS titles_count, SUM(total_copies) AS total_physical_books
FROM books 
GROUP BY category;
```

#### **Query 3: List all currently issued books that have not been returned**
```sql
SELECT i.issue_id, b.title, i.member_name, i.member_phone, i.issue_date, i.status 
FROM issue_records i
JOIN books b ON i.book_id = b.book_id
WHERE i.status = 'Issued'
ORDER BY i.issue_date ASC;
```

#### **Query 4: Calculate total circulation events and total overdue fines collected**
```sql
SELECT COUNT(*) AS total_circulations, SUM(fine_amount) AS total_fines_collected 
FROM issue_records;
```

#### **Query 5: Join `books` and `issue_records` to inspect borrowing history of Book #201**
```sql
SELECT 
    b.book_id, 
    b.title, 
    i.issue_id, 
    i.member_name, 
    i.issue_date, 
    i.return_date, 
    i.status, 
    i.fine_amount
FROM books b
JOIN issue_records i ON b.book_id = i.book_id
WHERE b.book_id = 201
ORDER BY i.issue_date DESC;
```

---

\pagebreak

## **6. PYTHON SOURCE CODE**
*(Refer to `database.py`, `test_connection.py`, and `main.py` in this directory for the full modular Python implementation)*

---

\pagebreak

## **7. TESTING & SAMPLE RUN OUTPUTS**

### **7.1 Complete Catalog Display (Menu Option 6)**
```
========================================================================================
                             LIBRARY BOOK CATALOG
========================================================================================
ID    Book Title                        Author              Category          Copies (Avail/Total)
----------------------------------------------------------------------------------------
205   Wings of Fire                     A. P. J. Abdul KalamBiography         2 / 3          
201   Computer Science with Python      Sumita Arora        Computer Science  4 / 5          
207   Fundamentals of Database Systems  Navathe & Elmasri   Computer Science  1 / 2          
202   Informatics Practices Class 12    Preeti Arora        Computer Science  3 / 5          
210   Introduction to Algorithms        Cormen & Leiserson  Computer Science  1 / 2          
209   Malgudi Days                      R. K. Narayan       Fiction           3 / 4          
206   The Discovery of India            Jawaharlal Nehru    History           2 / 2          
204   Mathematics for Class XII         R. D. Sharma        Mathematics       3 / 4          
203   Concepts of Physics (Vol 1)       H. C. Verma         Physics           2 / 4          
208   A Brief History of Time           Stephen Hawking     Science           2 / 3          
----------------------------------------------------------------------------------------
Total Titles: 10 | Total Physical Books: 34 | Available: 23
========================================================================================
```

### **7.2 Library Statistics & Overdue Fines (Menu Option 7)**
```
============================================================
              LIBRARY CIRCULATION STATISTICS
============================================================
Total Book Titles in Catalog : 10
Total Physical Volumes       : 34
Volumes Currently on Shelf   : 23
Lifetime Circulation Events  : 15
Books Currently Borrowed     : 7
Total Overdue Fines Collected: ₹40.00
============================================================
```

---

\pagebreak

## **8. CONCLUSION & FUTURE SCOPE**

### **Conclusion:**
The Library Management System successfully addresses the challenges of physical book circulation and inventory tracking. The implementation confirms how relational database technology and modular Python programming streamline catalog searches, prevent stock exhaustion, and automate late-return fine computations.

### **Future Scope:**
1. Barcode and RFID scanner integration for automated book check-outs without manual typing.
2. Web-based patron reservation portal where members can reserve high-demand books online.
3. Automated email notifications sent to borrowers 2 days prior to the 14-day due date.

---

\pagebreak

## **9. BIBLIOGRAPHY**

1. **NCERT Textbook:** *Computer Science with Python for Class XII*, NCERT.
2. **Preeti Arora & Sumita Arora:** *Computer Science & IP for Class 12*, Dhanpat Rai & Co.
3. **Delhi Public Library:** *Official Annual Report & History* (`https://dpl.gov.in/`).
4. **UNESCO:** *Public Library Manifesto and DDC Guidelines*.
5. **MySQL Documentation:** *MySQL 8.0 Reference Manual*, Oracle Corporation.
