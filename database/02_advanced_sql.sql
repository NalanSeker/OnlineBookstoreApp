USE OnlineBookstoreDB;
DROP PROCEDURE IF EXISTS GetCustomerOrderHistory;
CREATE PROCEDURE GetCustomerOrderHistory(
    IN p_customer_id INT )
SELECT c.customer_id,c.first_name,c.last_name,o.order_id,o.order_date,
    b.title,
    oi.quantity,
    oi.unit_price,
    (oi.quantity * oi.unit_price) AS subtotal,
    p.payment_status
FROM Customer c
INNER JOIN Orders o
    ON c.customer_id = o.customer_id
INNER JOIN OrderItem oi
    ON o.order_id = oi.order_id
INNER JOIN Book b
    ON oi.book_id = b.book_id
LEFT JOIN Payment p
    ON o.order_id = p.order_id
WHERE c.customer_id = p_customer_id
ORDER BY o.order_date DESC;

CALL GetCustomerOrderHistory(1);


USE OnlineBookstoreDB;
DROP PROCEDURE IF EXISTS GetCategorySalesReport;

CREATE PROCEDURE GetCategorySalesReport()
SELECT
    c.category_id,
    c.category_name,
    COUNT(b.book_id) AS total_books,
    AVG(b.price) AS average_price,
    SUM(b.stock_quantity) AS total_stock
FROM Book b
RIGHT JOIN Category c
    ON b.category_id = c.category_id
GROUP BY c.category_id, c.category_name
HAVING COUNT(b.book_id) >= 1
ORDER BY total_books DESC;

CALL GetCategorySalesReport();


USE OnlineBookstoreDB;

DROP FUNCTION IF EXISTS CalculateOrderTotal;

CREATE FUNCTION CalculateOrderTotal(
    p_order_id INT
)
RETURNS DECIMAL(10,2)
NOT DETERMINISTIC
READS SQL DATA
RETURN (
    SELECT COALESCE(SUM(quantity * unit_price), 0)
    FROM OrderItem
    WHERE order_id = p_order_id
);

SELECT CalculateOrderTotal(2) AS order_total;


USE OnlineBookstoreDB;

DROP FUNCTION IF EXISTS GetBookUnitsSold;

CREATE FUNCTION GetBookUnitsSold(
    p_book_id INT
)
RETURNS INT
NOT DETERMINISTIC
READS SQL DATA
RETURN (
    SELECT COALESCE(SUM(oi.quantity), 0)
    FROM OrderItem oi
    INNER JOIN Orders o ON oi.order_id = o.order_id
    INNER JOIN Payment p ON o.order_id = p.order_id
    WHERE oi.book_id = p_book_id
      AND o.order_status <> 'Cancelled'
      AND p.payment_status = 'Successful'
);

SELECT GetBookUnitsSold(2) AS total_units_sold;

SELECT
    b.book_id,
    b.title,
    SUM(oi.quantity) AS total_sold
FROM Book b
INNER JOIN OrderItem oi ON b.book_id = oi.book_id
INNER JOIN Orders o ON oi.order_id = o.order_id
INNER JOIN Payment p ON o.order_id = p.order_id
WHERE b.book_id = 2
  AND o.order_status <> 'Cancelled'
  AND p.payment_status = 'Successful'
GROUP BY b.book_id, b.title;


USE OnlineBookstoreDB;

CREATE OR REPLACE VIEW CustomerOrderOverview AS
SELECT
    c.customer_id,
    c.first_name,
    c.last_name,
    c.email,
    o.order_id,
    o.order_date,
    o.total_amount,
    o.order_status,
    p.payment_status,
    p.payment_method
FROM Customer c
LEFT JOIN Orders o
    ON c.customer_id = o.customer_id
LEFT JOIN Payment p
    ON o.order_id = p.order_id;

SELECT * FROM CustomerOrderOverview;


CREATE OR REPLACE VIEW BookSalesPerformance AS
SELECT
    b.book_id,
    b.title,
    b.price,
    COUNT(DISTINCT o.order_id) AS total_orders,
    SUM(oi.quantity) AS total_units_sold,
    SUM(oi.quantity * oi.unit_price) AS total_revenue,
    AVG(oi.unit_price) AS average_selling_price
FROM Book b
INNER JOIN OrderItem oi
    ON b.book_id = oi.book_id
INNER JOIN Orders o
    ON oi.order_id = o.order_id
INNER JOIN Payment p
    ON o.order_id = p.order_id
WHERE p.payment_status = 'Successful'
AND b.price > (
    SELECT AVG(price)
    FROM Book
)
GROUP BY b.book_id, b.title, b.price;

SELECT * FROM BookSalesPerformance;

USE OnlineBookstoreDB;

DROP TRIGGER IF EXISTS ReduceBookStock;

CREATE TRIGGER ReduceBookStock
BEFORE INSERT ON OrderItem
FOR EACH ROW
UPDATE Book
SET stock_quantity = stock_quantity - NEW.quantity
WHERE book_id = NEW.book_id;

USE OnlineBookstoreDB;

DROP TRIGGER IF EXISTS RestoreBookStock;

CREATE TRIGGER RestoreBookStock
AFTER UPDATE ON Orders
FOR EACH ROW
UPDATE Book b
INNER JOIN OrderItem oi
    ON b.book_id = oi.book_id
SET b.stock_quantity = b.stock_quantity + oi.quantity
WHERE oi.order_id = NEW.order_id
AND OLD.order_status <> 'Cancelled'
AND NEW.order_status = 'Cancelled';


INSERT INTO Orders
(customer_id, address_id, order_date, total_amount, order_status)
VALUES
(1, 1, NOW(), 350.00, 'Pending');

INSERT INTO OrderItem
(order_id, book_id, quantity, unit_price)
VALUES
(11, 2, 1, 350.00);

SELECT book_id, title, stock_quantity
FROM Book
WHERE book_id = 2;

UPDATE Orders
SET order_status = 'Cancelled'
WHERE order_id = 11;

SELECT book_id, title, stock_quantity
FROM Book
WHERE book_id = 2;


USE OnlineBookstoreDB;

START TRANSACTION;

INSERT INTO Orders
(customer_id, address_id, order_date, total_amount, order_status)
VALUES
(2, 2, NOW(), 180.00, 'Processing');

SET @new_order_id = LAST_INSERT_ID();

INSERT INTO OrderItem
(order_id, book_id, quantity, unit_price)
VALUES
(@new_order_id, 3, 1, 180.00);

INSERT INTO Payment
(order_id, payment_date, payment_method,
 payment_status, amount, transaction_reference)
VALUES
(@new_order_id, NOW(), 'Credit Card',
 'Successful', 180.00, 'TXN_TRANSACTION_01');

COMMIT;

SELECT * FROM Orders
WHERE order_id = @new_order_id;

SELECT * FROM OrderItem
WHERE order_id = @new_order_id;

SELECT * FROM Payment
WHERE order_id = @new_order_id;

SELECT book_id, title, stock_quantity
FROM Book
WHERE book_id = 3;


USE OnlineBookstoreDB;
START TRANSACTION;
UPDATE Orders
SET order_status = 'Cancelled'
WHERE order_id = 12;
COMMIT;
SELECT
    o.order_id,
    o.order_status,
    p.payment_status,
    p.amount
FROM Orders o
INNER JOIN Payment p
    ON o.order_id = p.order_id
WHERE o.order_id = 12;
-- Check restored stock
SELECT
    book_id,
    title,
    stock_quantity
FROM Book
WHERE book_id = 3;

SELECT *
FROM OrderItem
WHERE order_id = 12;


SELECT *
FROM Payment
WHERE order_id = 12;
