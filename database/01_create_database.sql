CREATE DATABASE OnlineBookstoreDB;


USE OnlineBookstoreDB;

-- 1. CUSTOMER
CREATE TABLE Customer (
    customer_id INT AUTO_INCREMENT PRIMARY KEY,
    first_name VARCHAR(50) NOT NULL,
    last_name VARCHAR(50) NOT NULL,
    email VARCHAR(100) NOT NULL UNIQUE,
    password_hash VARCHAR(255) NOT NULL,
    phone VARCHAR(20) NULL,
    registration_date DATETIME NOT NULL
);

-- 2. ADDRESS
CREATE TABLE Address (
    address_id INT AUTO_INCREMENT PRIMARY KEY,
    customer_id INT NOT NULL,
    address_line VARCHAR(255) NOT NULL,
    city VARCHAR(100) NOT NULL,
    postal_code VARCHAR(20) NOT NULL,
    country VARCHAR(100) NOT NULL,

    UNIQUE (customer_id, address_id),

    CONSTRAINT fk_address_customer
    FOREIGN KEY (customer_id)
    REFERENCES Customer(customer_id)
);

-- 3. CATEGORY
CREATE TABLE Category (
    category_id INT AUTO_INCREMENT PRIMARY KEY,
    category_name VARCHAR(100) NOT NULL UNIQUE,
    description TEXT NULL
);

-- 4. AUTHOR
CREATE TABLE Author (
    author_id INT AUTO_INCREMENT PRIMARY KEY,
    first_name VARCHAR(100) NOT NULL,
    last_name VARCHAR(100) NOT NULL,
    biography TEXT NULL
);

-- 5. BOOK
CREATE TABLE Book (
    book_id INT AUTO_INCREMENT PRIMARY KEY,
    title VARCHAR(200) NOT NULL,
    isbn VARCHAR(13) NOT NULL UNIQUE,
    category_id INT NOT NULL,
    price DECIMAL(10,2) NOT NULL,
    stock_quantity INT NOT NULL,
    publication_date DATE NULL,
    description TEXT NULL,

    CONSTRAINT fk_book_category
    FOREIGN KEY (category_id)
    REFERENCES Category(category_id),

    CHECK (price >= 0),
    CHECK (stock_quantity >= 0)
);

-- 6. BOOKAUTHOR
CREATE TABLE BookAuthor (
    book_id INT NOT NULL,
    author_id INT NOT NULL,

    PRIMARY KEY (book_id, author_id),

    CONSTRAINT fk_bookauthor_book
    FOREIGN KEY (book_id)
    REFERENCES Book(book_id),

    CONSTRAINT fk_bookauthor_author
    FOREIGN KEY (author_id)
    REFERENCES Author(author_id)
);

-- 7. ORDERS
CREATE TABLE Orders (
    order_id INT AUTO_INCREMENT PRIMARY KEY,
    customer_id INT NOT NULL,
    address_id INT NOT NULL,
    order_date DATETIME NOT NULL,
    total_amount DECIMAL(10,2) NOT NULL,
    order_status VARCHAR(20) NOT NULL,

    CONSTRAINT fk_orders_customer
    FOREIGN KEY (customer_id)
    REFERENCES Customer(customer_id),

    CONSTRAINT fk_orders_address
    FOREIGN KEY (customer_id, address_id)
    REFERENCES Address(customer_id, address_id),

    CHECK (total_amount >= 0),

    CHECK (order_status IN (
        'Pending',
        'Processing',
        'Shipped',
        'Delivered',
        'Cancelled'
    ))
);

-- 8. ORDERITEM
CREATE TABLE OrderItem (
    order_id INT NOT NULL,
    book_id INT NOT NULL,
    quantity INT NOT NULL,
    unit_price DECIMAL(10,2) NOT NULL,

    PRIMARY KEY (order_id, book_id),

    CONSTRAINT fk_orderitem_order
    FOREIGN KEY (order_id)
    REFERENCES Orders(order_id),

    CONSTRAINT fk_orderitem_book
    FOREIGN KEY (book_id)
    REFERENCES Book(book_id),

    CHECK (quantity > 0),
    CHECK (unit_price >= 0)
);

-- 9. PAYMENT
CREATE TABLE Payment (
    payment_id INT AUTO_INCREMENT PRIMARY KEY,
    order_id INT NOT NULL UNIQUE,
    payment_date DATETIME NULL,
    payment_method VARCHAR(30) NOT NULL,
    payment_status VARCHAR(20) NOT NULL,
    amount DECIMAL(10,2) NOT NULL,
    transaction_reference VARCHAR(100) UNIQUE NULL,

    CONSTRAINT fk_payment_order
    FOREIGN KEY (order_id)
    REFERENCES Orders(order_id),

    CHECK (payment_status IN (
        'Pending',
        'Successful',
        'Failed'
    )),

    CHECK (amount >= 0)
);



USE OnlineBookstoreDB;

-- CUSTOMER
INSERT INTO Customer
(first_name, last_name, email, password_hash, phone, registration_date)
VALUES
('Nalan', 'Seker', 'nalan@example.com', 'hash001', '05551111111', '2026-01-10 10:00:00'),
('Ahmet', 'Yilmaz', 'ahmet@example.com', 'hash002', '05552222222', '2026-01-11 11:00:00'),
('Elif', 'Demir', 'elif@example.com', 'hash003', '05553333333', '2026-01-12 12:00:00'),
('Mehmet', 'Kaya', 'mehmet@example.com', 'hash004', '05554444444', '2026-01-13 13:00:00'),
('Zeynep', 'Celik', 'zeynep@example.com', 'hash005', '05555555555', '2026-01-14 14:00:00'),
('Burak', 'Arslan', 'burak@example.com', 'hash006', '05556666666', '2026-01-15 15:00:00'),
('Ayse', 'Yildiz', 'ayse@example.com', 'hash007', '05557777777', '2026-01-16 16:00:00'),
('Can', 'Ozturk', 'can@example.com', 'hash008', '05558888888', '2026-01-17 17:00:00'),
('Merve', 'Aydin', 'merve@example.com', 'hash009', '05559999999', '2026-01-18 18:00:00'),
('Emre', 'Sahin', 'emre@example.com', 'hash010', '05550000000', '2026-01-19 19:00:00');

-- ADDRESS
INSERT INTO Address
(customer_id, address_line, city, postal_code, country)
VALUES
(1, 'Bagdat Street No 15', 'Istanbul', '34728', 'Turkey'),
(2, 'Ataturk Street No 24', 'Ankara', '06000', 'Turkey'),
(3, 'Alsancak Street No 10', 'Izmir', '35220', 'Turkey'),
(4, 'Konyaalti Street No 8', 'Antalya', '07070', 'Turkey'),
(5, 'Mithatpasa Street No 32', 'Eskisehir', '26000', 'Turkey'),
(6, 'Cumhuriyet Street No 12', 'Bursa', '16000', 'Turkey'),
(7, 'Moda Street No 21', 'Istanbul', '34710', 'Turkey'),
(8, 'Bahcelievler Street No 5', 'Ankara', '06490', 'Turkey'),
(9, 'Guzelyali Street No 18', 'Izmir', '35290', 'Turkey'),
(10, 'Lara Street No 40', 'Antalya', '07230', 'Turkey');

-- CATEGORY
INSERT INTO Category
(category_name, description)
VALUES
('Fiction', 'Fictional stories and novels'),
('Science', 'Scientific books and discoveries'),
('Technology', 'Programming and technology books'),
('History', 'Historical events and biographies'),
('Romance', 'Romantic novels and stories'),
('Mystery', 'Mystery and detective novels'),
('Fantasy', 'Fantasy worlds and adventures'),
('Biography', 'Books about real peoples lives'),
('Psychology', 'Psychology and human behavior'),
('Education', 'Educational and academic books');

-- AUTHOR
INSERT INTO Author
(first_name, last_name, biography)
VALUES
('George', 'Orwell', 'British novelist and essayist'),
('J K', 'Rowling', 'British fantasy author'),
('Paulo', 'Coelho', 'Brazilian novelist'),
('Dan', 'Brown', 'American thriller writer'),
('Stephen', 'King', 'American horror novelist'),
('Agatha', 'Christie', 'British mystery writer'),
('Yuval', 'Harari', 'Historian and author'),
('Robert', 'Martin', 'Software engineer and author'),
('Jane', 'Austen', 'English novelist'),
('Adam', 'Smith', 'Scottish economist');

-- The original report contains a second Author insertion.
INSERT INTO Author
(first_name, last_name, biography)
VALUES
('George', 'Orwell', 'British novelist and essayist'),
('J K', 'Rowling', 'British fantasy author'),
('Paulo', 'Coelho', 'Brazilian novelist'),
('Dan', 'Brown', 'American thriller writer'),
('Stephen', 'King', 'American horror novelist'),
('Agatha', 'Christie', 'British mystery writer'),
('Yuval', 'Harari', 'Historian and author'),
('Robert', 'Martin', 'Software engineer and author'),
('Jane', 'Austen', 'English novelist'),
('Adam', 'Smith', 'Scottish economist');


SELECT 'Customer' AS table_name, COUNT(*) AS total_records FROM Customer
UNION ALL
SELECT 'Address', COUNT(*) FROM Address
UNION ALL
SELECT 'Category', COUNT(*) FROM Category
UNION ALL
SELECT 'Author', COUNT(*) FROM Author;



USE OnlineBookstoreDB;

-- BOOK
INSERT INTO Book
(title, isbn, category_id, price, stock_quantity,
 publication_date, description)
VALUES
('1984', '9780451524935', 1, 250.00, 30, '1949-06-08', 'Dystopian novel'),
('Harry Potter', '9780747532699', 7, 350.00, 25, '1997-06-26', 'Fantasy adventure novel'),
('The Alchemist', '9780062315007', 1, 180.00, 40, '1988-01-01', 'Inspirational novel'),
('The Da Vinci Code', '9780307474278', 6, 290.00, 20, '2003-03-18', 'Mystery thriller'),
('The Shining', '9780307743657', 6, 220.00, 15, '1977-01-28', 'Horror novel'),
('Murder on the Orient Express', '9780062693662', 6, 200.00, 35, '1934-01-01', 'Detective mystery'),
('Sapiens', '9780062316097', 4, 320.00, 18, '2011-01-01', 'History of humankind'),
('Clean Code', '9780132350884', 3, 450.00, 12, '2008-08-01', 'Software development guide'),
('Pride and Prejudice', '9780141439518', 5, 190.00, 28, '1813-01-28', 'Classic romance novel'),
('The Wealth of Nations', '9781505577123', 2, 400.00, 10, '1776-03-09', 'Economics and society');

-- BOOKAUTHOR
INSERT INTO BookAuthor (book_id, author_id)
VALUES
(1, 1),
(2, 2),
(3, 3),
(4, 4),
(5, 5),
(6, 6),
(7, 7),
(8, 8),
(9, 9),
(10, 10);

-- ORDERS
INSERT INTO Orders
(customer_id, address_id, order_date, total_amount, order_status)
VALUES
(1, 1, '2026-02-01 10:00:00', 250.00, 'Delivered'),
(2, 2, '2026-02-02 11:00:00', 700.00, 'Shipped'),
(3, 3, '2026-02-03 12:00:00', 180.00, 'Processing'),
(4, 4, '2026-02-04 13:00:00', 580.00, 'Delivered'),
(5, 5, '2026-02-05 14:00:00', 440.00, 'Shipped'),
(6, 6, '2026-02-06 15:00:00', 200.00, 'Delivered'),
(7, 7, '2026-02-07 16:00:00', 640.00, 'Processing'),
(8, 8, '2026-02-08 17:00:00', 450.00, 'Pending'),
(9, 9, '2026-02-09 18:00:00', 380.00, 'Delivered'),
(10, 10, '2026-02-10 19:00:00', 400.00, 'Pending');

-- ORDERITEM
INSERT INTO OrderItem
(order_id, book_id, quantity, unit_price)
VALUES
(1, 1, 1, 250.00),
(2, 2, 2, 350.00),
(3, 3, 1, 180.00),
(4, 4, 2, 290.00),
(5, 5, 2, 220.00),
(6, 6, 1, 200.00),
(7, 7, 2, 320.00),
(8, 8, 1, 450.00),
(9, 9, 2, 190.00),
(10, 10, 1, 400.00);

-- PAYMENT
INSERT INTO Payment
(order_id, payment_date, payment_method, payment_status,
 amount, transaction_reference)
VALUES
(1, '2026-02-01 10:05:00', 'Credit Card', 'Successful', 250.00, 'TXN1001'),
(2, '2026-02-02 11:05:00', 'Credit Card', 'Successful', 700.00, 'TXN1002'),
(3, '2026-02-03 12:05:00', 'Bank Transfer', 'Successful', 180.00, 'TXN1003'),
(4, '2026-02-04 13:05:00', 'Credit Card', 'Successful', 580.00, 'TXN1004'),
(5, '2026-02-05 14:05:00', 'Debit Card', 'Successful', 440.00, 'TXN1005'),
(6, '2026-02-06 15:05:00', 'Credit Card', 'Successful', 200.00, 'TXN1006'),
(7, '2026-02-07 16:05:00', 'Bank Transfer', 'Successful', 640.00, 'TXN1007'),
(8, NULL, 'Credit Card', 'Pending', 450.00, NULL),
(9, '2026-02-09 18:05:00', 'Debit Card', 'Successful', 380.00, 'TXN1009'),
(10, NULL, 'Credit Card', 'Pending', 400.00, NULL);

SELECT 'Book' AS table_name, COUNT(*) AS total_records FROM Book
UNION ALL
SELECT 'BookAuthor', COUNT(*) FROM BookAuthor
UNION ALL
SELECT 'Orders', COUNT(*) FROM Orders
UNION ALL
SELECT 'OrderItem', COUNT(*) FROM OrderItem
UNION ALL
SELECT 'Payment', COUNT(*) FROM Payment;




