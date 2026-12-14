-- =====================================================================
-- LEARNING SHOP - the separate database for your thread project
-- =====================================================================
--
-- This file creates and fills ONE database: learning_shop.
-- It never touches your other databases (sampleEcomDB, ktkcompany,
-- sharucollege) or their tables. The first two lines make sure of that:
-- every statement below runs inside learning_shop.
--
-- HOW TO RUN
--   MySQL Workbench -> File -> Open SQL Script -> this file -> lightning icon.
--
-- SAFE TO RUN AGAIN
--   CREATE ... IF NOT EXISTS only creates what is missing, and
--   INSERT IGNORE skips sample rows that are already there. Your own rows
--   are kept. (That is "idempotent" - remember lesson 3 of HTTP!)
--
-- TO START COMPLETELY FRESH (deletes ONLY learning_shop):
--   DROP DATABASE learning_shop;      then run this file again.
--
-- TABLES
--   customers 1---* orders 1---* order_items *---1 products
-- =====================================================================

CREATE DATABASE IF NOT EXISTS learning_shop;
USE learning_shop;


-- ---------------------------------------------------------------------
-- products: what the shop sells
-- ---------------------------------------------------------------------
CREATE TABLE IF NOT EXISTS products (
    product_id   INT AUTO_INCREMENT PRIMARY KEY,
    product_name VARCHAR(100)  NOT NULL UNIQUE,
    category     VARCHAR(50)   NOT NULL,
    price        DECIMAL(10,2) NOT NULL CHECK (price > 0),
    stock        INT           NOT NULL DEFAULT 0 CHECK (stock >= 0),
    created_at   TIMESTAMP     NOT NULL DEFAULT CURRENT_TIMESTAMP
);

-- ---------------------------------------------------------------------
-- customers: who buys
-- ---------------------------------------------------------------------
CREATE TABLE IF NOT EXISTS customers (
    customer_id INT AUTO_INCREMENT PRIMARY KEY,
    full_name   VARCHAR(100) NOT NULL,
    email       VARCHAR(100) NOT NULL UNIQUE,
    phone       VARCHAR(15),
    city        VARCHAR(50),
    created_at  TIMESTAMP    NOT NULL DEFAULT CURRENT_TIMESTAMP
);

-- ---------------------------------------------------------------------
-- orders: one row per checkout
-- ---------------------------------------------------------------------
CREATE TABLE IF NOT EXISTS orders (
    order_id    INT AUTO_INCREMENT PRIMARY KEY,
    customer_id INT         NOT NULL,
    status      VARCHAR(20) NOT NULL DEFAULT 'placed'
                CHECK (status IN ('placed', 'shipped', 'delivered', 'cancelled')),
    ordered_at  TIMESTAMP   NOT NULL DEFAULT CURRENT_TIMESTAMP,
    FOREIGN KEY (customer_id) REFERENCES customers (customer_id)
);

-- ---------------------------------------------------------------------
-- order_items: the lines of an order (which product, how many, at what price)
-- unit_price is copied from products at order time, so a later price
-- change does not change old bills.
-- ---------------------------------------------------------------------
CREATE TABLE IF NOT EXISTS order_items (
    order_id   INT           NOT NULL,
    product_id INT           NOT NULL,
    quantity   INT           NOT NULL CHECK (quantity > 0),
    unit_price DECIMAL(10,2) NOT NULL,
    PRIMARY KEY (order_id, product_id),
    FOREIGN KEY (order_id) REFERENCES orders (order_id) ON DELETE CASCADE,
    FOREIGN KEY (product_id) REFERENCES products (product_id)
);


-- ---------------------------------------------------------------------
-- Sample data (fixed ids, so running the file again adds nothing twice)
-- ---------------------------------------------------------------------
INSERT IGNORE INTO products (product_id, product_name, category, price, stock) VALUES
    (1, 'Wireless Mouse',          'Electronics',  599.00,  50),
    (2, 'Mechanical Keyboard',     'Electronics', 2499.50,  20),
    (3, 'Cotton T-Shirt',          'Clothing',     399.00, 100),
    (4, 'Steel Water Bottle',      'Kitchen',      249.99,  75),
    (5, 'Python Programming Book', 'Books',        899.00,  15),
    (6, 'Masala Chai Powder 250g', 'Grocery',      180.00,   0);   -- out of stock

INSERT IGNORE INTO customers (customer_id, full_name, email, phone, city) VALUES
    (1, 'Priya Raman', 'priya@example.com', '9876543210', 'Chennai'),
    (2, 'Arun Kumar',  'arun@example.com',  '9123456780', 'Bengaluru'),
    (3, 'Meena Iyer',  'meena@example.com', NULL,         'Coimbatore');  -- no orders yet

INSERT IGNORE INTO orders (order_id, customer_id, status, ordered_at) VALUES
    (1, 1, 'delivered', '2026-11-02 10:15:00'),
    (2, 1, 'shipped',   '2026-12-01 18:40:00'),
    (3, 2, 'placed',    '2026-12-10 09:05:00'),
    (4, 2, 'cancelled', '2026-12-11 20:30:00');

INSERT IGNORE INTO order_items (order_id, product_id, quantity, unit_price) VALUES
    (1, 1, 1,  599.00),
    (1, 4, 2,  249.99),
    (2, 5, 1,  899.00),
    (3, 2, 1, 2499.50),
    (3, 3, 3,  399.00),
    (4, 6, 1,  180.00);


-- Check: you should see 6 products, 3 customers, 4 orders, 6 order_items.
SELECT 'products' AS table_name, COUNT(*) AS row_count FROM products
UNION ALL SELECT 'customers',   COUNT(*) FROM customers
UNION ALL SELECT 'orders',      COUNT(*) FROM orders
UNION ALL SELECT 'order_items', COUNT(*) FROM order_items;
