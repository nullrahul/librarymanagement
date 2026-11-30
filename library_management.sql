-- =======================================================
-- LIBRARY MANAGEMENT SYSTEM
-- Class 12 Computer Science / Informatics Practices Project
-- Database: library_management
-- =======================================================

-- 1. CREATE DATABASE
CREATE DATABASE IF NOT EXISTS library_management;
USE library_management;

-- 2. CREATE TABLES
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

-- 3. INSERT SAMPLE BOOKS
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
(210, 'Introduction to Algorithms', 'Cormen & Leiserson', 'Computer Science', '978-8177010', 1, 2)
ON DUPLICATE KEY UPDATE title=VALUES(title);

-- 4. INSERT SAMPLE ISSUE RECORDS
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

-- =======================================================
-- 5. IMPORTANT CLASS 12 SQL QUERIES (For Practical & Viva)
-- =======================================================

-- Query 1: Display all books in the library ordered by category and title
SELECT book_id, title, author, category, copies_available, total_copies 
FROM books 
ORDER BY category, title;

-- Query 2: Display count of books available in each subject category
SELECT category, COUNT(*) AS titles_count, SUM(total_copies) AS total_physical_books
FROM books 
GROUP BY category;

-- Query 3: Display all books that are currently issued and have not been returned
SELECT i.issue_id, b.title, i.member_name, i.member_phone, i.issue_date, i.status 
FROM issue_records i
JOIN books b ON i.book_id = b.book_id
WHERE i.status = 'Issued'
ORDER BY i.issue_date ASC;

-- Query 4: Total fine collected and total number of borrowing transactions
SELECT COUNT(*) AS total_circulations, SUM(fine_amount) AS total_fines_collected 
FROM issue_records;

-- Query 5: Join books and issue_records to view borrowing history for a specific book
SELECT b.book_id, b.title, i.issue_id, i.member_name, i.issue_date, i.return_date, i.status, i.fine_amount
FROM books b
JOIN issue_records i ON b.book_id = i.book_id
WHERE b.book_id = 201
ORDER BY i.issue_date DESC;

-- Query 6: Find all Computer Science books with available copies
SELECT book_id, title, author, copies_available 
FROM books 
WHERE category = 'Computer Science' AND copies_available > 0;

-- Query 7: Search for books by title or author keyword using LIKE
SELECT book_id, title, author, category, copies_available 
FROM books 
WHERE title LIKE '%Python%' OR author LIKE '%Sharma%';
