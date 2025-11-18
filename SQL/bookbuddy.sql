-- drop DATABASE bookbuddy;
CREATE DATABASE IF NOT EXISTS bookbuddy  CHARACTER SET utf8mb4  COLLATE utf8mb4_unicode_ci;
USE bookbuddy;

CREATE TABLE IF NOT EXISTS book (
    book_id INT AUTO_INCREMENT PRIMARY KEY,
    title VARCHAR(200) NOT NULL,
    author VARCHAR(160) NOT NULL,
    isbn VARCHAR(20) NOT NULL UNIQUE,
    borrowed TINYINT(1) NOT NULL DEFAULT 0
);

INSERT INTO book (title, author, isbn, borrowed) VALUES --  0- available, 1- borowwed
('Book1', 'Autor1', '1234-1234-1234-1111', 0),
('Book2', 'Autor2', '1234-1234-1234-2222', 0),
('Book3', 'Autor3', '1234-1234-1234-3333', 1),
('Book4', 'Autor4', '1234-1234-1234-4444', 0);
SELECT * from book;

CREATE TABLE IF NOT EXISTS customer (
    customer_id INT AUTO_INCREMENT PRIMARY KEY,
    name VARCHAR(160) NOT NULL,
    customer_number VARCHAR(20) NOT NULL UNIQUE
);

INSERT INTO customer (name, customer_number) VALUES 
('Customer1', 10001),
('Customer2', 10002),
('Customer3', 10003),
('Customer4', 10004);
SELECT * from customer;

CREATE TABLE IF NOT EXISTS loan (
    loan_id INT AUTO_INCREMENT PRIMARY KEY,
    book_id INT NOT NULL,
    customer_id INT NOT NULL,
    loan_date DATE NOT NULL,
    FOREIGN KEY (book_id) REFERENCES book(book_id) ON DELETE CASCADE,
    FOREIGN KEY (customer_id) REFERENCES customer(customer_id) ON DELETE CASCADE
);
INSERT INTO loan (book_id, customer_id, loan_date) VALUES 
(3, 1, '2025-11-17');
SELECT * from loan;