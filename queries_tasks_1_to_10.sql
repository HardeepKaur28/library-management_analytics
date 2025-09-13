SELECT * FROM books;
SELECT * FROM branch;
SELECT * FROM employees;
SELECT * FROM issued_status;
SELECT * FROM members;
SELECT * FROM return_status;

-- Project Task 
-- Task 1. Create a New Book Record 
INSERT INTO books (isbn , book_title, category , rental_price , status , author , publisher) 
VALUES (
'978-1-60129-456-2', 
'To Kill a Mockingbird',
 'Classic',
 6.00, 
 'yes', 
 'Harper Lee', 
 'J.B. Lippincott & Co.') ;
SELECT * from books;

-- Task 2: Update an Existing Member's Address
SELECT * FROM members;
UPDATE members
SET member_address = '128 Star St'
WHERE member_id = 'C102';
SELECT * FROM members
WHERE member_id = 'C102';

-- Task 3: Delete a Record from the Issued Status Table 
SELECT * FROM issued_status;
DELETE FROM issued_status
WHERE issued_id = 'IS121';
SELECT * FROM issued_status 
WHERE issued_id = 'IS121';

-- Task 4: Retrieve All Books Issued by a Specific Employee 
SELECT * FROM issued_status;
SELECT * FROM issued_status
WHERE issued_emp_id = 'E104';

-- Task 5: List Members Who Have Issued More Than One Book
SELECT * FROM issued_status;
SELECT 
issued_emp_id ,
COUNT(issued_id) as total_book_issued
FROM issued_status
GROUP BY issued_emp_id
HAVING COUNT(issued_id) > 1 ;

-- CTAS (Create Table As Select)
-- Task 6: Create Summary Tables: Used CTAS to generate new tables based on query results - each book and total book_issued_cnt**
CREATE TABLE book_summary
AS 
SELECT 
b.isbn,
b.book_title,
COUNT(ist.issued_id) as no_issued
FROM books as b
JOIN issued_status as ist
ON ist.issued_book_isbn = b.isbn
GROUP BY 1 , 2 ;

SELECT * FROM book_summary;

-- Task 7. Retrieve All Books in a Specific Category:
SELECT * FROM books ;
SELECT * FROM books
WHERE category = 'Fantasy';

-- Task 8: Find Total Rental Income by Category:
SELECT * FROM books;
SELECT
b.category ,
SUM(b.rental_price)
FROM books as b
JOIN issued_status as ist
ON ist.issued_book_isbn = b.isbn
GROUP BY 1  ;

 -- TASK 9:  List Members Who Registered in Betweens data :
 SELECT * FROM members ;
 SELECT * FROM members
 WHERE reg_date BETWEEN '2022-06-01' AND '2024-08-31';
 
 -- Task 10: Retrieve the List of Books Not Yet Returned
 SELECT * FROM issued_status;
SELECT 
DISTINCT ist.issued_book_name , issued_member_id
FROM issued_status as ist
LEFT JOIN
return_status as rs
ON rs.issued_id = ist.issued_id
WHERE rs.return_id IS NULL; 
