-- =====================================================================
-- MYSQL PRACTICE: FOOD DELIVERY APP
-- =====================================================================
--
-- STORY
-- -----
-- You just joined the data team of a small food delivery app (think of a
-- tiny Swiggy). Customers order from restaurants, delivery partners carry
-- the food. Managers from different teams keep asking you questions. Each
-- question below is one of their requests: answer it with SQL.
--
-- HOW TO USE
-- ----------
-- 1. Run this WHOLE file once (MySQL Workbench: lightning icon). It creates
--    a separate database "food_delivery_practice" with sample data.
--    Run it again any time to reset the data to the start.
-- 2. Read the tables below, then answer the questions at the bottom.
-- 3. Write your answers in learning/05_mysql/my_solutions/answers.sql.
--    Then type /review-practice in Claude Code to get them checked.
--
-- TABLES (how they connect)
-- -------------------------
--   customers 1---* orders *---1 restaurants 1---* menu_items
--                     |                                |
--                     *---1 delivery_partners          |
--                     |                                |
--                     1---* order_items *--------------1
--
--   customers.referred_by -> customers.customer_id  (who invited them)
-- =====================================================================


-- ---------------------------------------------------------------------
-- SETUP: create the database and tables
-- ---------------------------------------------------------------------
DROP DATABASE IF EXISTS food_delivery_practice;
CREATE DATABASE food_delivery_practice;
USE food_delivery_practice;

CREATE TABLE customers (
    customer_id INT AUTO_INCREMENT PRIMARY KEY,
    full_name   VARCHAR(100) NOT NULL,
    phone       VARCHAR(15)  NOT NULL UNIQUE,
    email       VARCHAR(100) UNIQUE,            -- NULL = customer gave no email
    city        VARCHAR(50)  NOT NULL,
    joined_on   DATE         NOT NULL,
    referred_by INT NULL,                       -- another customer who invited them
    FOREIGN KEY (referred_by) REFERENCES customers(customer_id)
);

CREATE TABLE restaurants (
    restaurant_id INT AUTO_INCREMENT PRIMARY KEY,
    name          VARCHAR(100) NOT NULL,
    city          VARCHAR(50)  NOT NULL,
    cuisine       VARCHAR(50)  NOT NULL,
    rating        DECIMAL(2, 1),                -- NULL = new, not rated yet
    is_open       BOOLEAN NOT NULL DEFAULT TRUE
);

CREATE TABLE menu_items (
    item_id       INT AUTO_INCREMENT PRIMARY KEY,
    restaurant_id INT NOT NULL,
    item_name     VARCHAR(100) NOT NULL,
    category      VARCHAR(30)  NOT NULL,        -- Starter, Main, Dessert, Drink
    price         DECIMAL(8, 2) NOT NULL CHECK (price > 0),
    is_veg        BOOLEAN NOT NULL,
    FOREIGN KEY (restaurant_id) REFERENCES restaurants(restaurant_id)
);

CREATE TABLE delivery_partners (
    partner_id INT AUTO_INCREMENT PRIMARY KEY,
    full_name  VARCHAR(100) NOT NULL,
    phone      VARCHAR(15)  NOT NULL UNIQUE,
    vehicle    VARCHAR(20)  NOT NULL,           -- Bike, Scooter, Cycle
    city       VARCHAR(50)  NOT NULL
);

CREATE TABLE orders (
    order_id      INT AUTO_INCREMENT PRIMARY KEY,
    customer_id   INT NOT NULL,
    restaurant_id INT NOT NULL,
    partner_id    INT NULL,                     -- NULL = no partner assigned yet
    order_time    DATETIME NOT NULL,
    status        ENUM('PLACED', 'PREPARING', 'OUT_FOR_DELIVERY', 'DELIVERED', 'CANCELLED')
                  NOT NULL DEFAULT 'PLACED',
    delivery_fee  DECIMAL(6, 2) NOT NULL DEFAULT 30.00,   -- charged ONCE per order
    FOREIGN KEY (customer_id)   REFERENCES customers(customer_id),
    FOREIGN KEY (restaurant_id) REFERENCES restaurants(restaurant_id),
    FOREIGN KEY (partner_id)    REFERENCES delivery_partners(partner_id)
);

CREATE TABLE order_items (
    order_id       INT NOT NULL,
    item_id        INT NOT NULL,
    quantity       INT NOT NULL CHECK (quantity > 0),
    price_at_order DECIMAL(8, 2) NOT NULL,      -- price on the day of the order
    PRIMARY KEY (order_id, item_id),
    FOREIGN KEY (order_id) REFERENCES orders(order_id),
    FOREIGN KEY (item_id)  REFERENCES menu_items(item_id)
);


-- ---------------------------------------------------------------------
-- SETUP: sample data
-- ---------------------------------------------------------------------

-- Customers who joined on their own (no referrer)
INSERT INTO customers (customer_id, full_name, phone, email, city, joined_on, referred_by) VALUES
    (1, 'Aarav Sharma', '9876500001', 'aarav@mail.com',  'Bengaluru', '2023-01-15', NULL),
    (2, 'Priya Patel',  '9876500002', 'priya@mail.com',  'Mumbai',    '2023-03-02', NULL),
    (4, 'Sneha Nair',   '9876500004', 'sneha@mail.com',  'Chennai',   '2023-09-11', NULL),
    (9, 'Arjun Mehta',  '9876500009', 'arjun@mail.com',  'Delhi',     '2024-10-12', NULL);

-- Customers who were invited by another customer
INSERT INTO customers (customer_id, full_name, phone, email, city, joined_on, referred_by) VALUES
    (3,  'Rohan Verma',  '9876500003', NULL,               'Bengaluru', '2023-06-20', 1),
    (5,  'Vikram Singh', '9876500005', 'vikram@mail.com',  'Delhi',     '2024-01-05', 2),
    (6,  'Ananya Das',   '9876500006', NULL,               'Mumbai',    '2024-02-18', 2),
    (7,  'Karthik Iyer', '9876500007', 'karthik@mail.com', 'Chennai',   '2024-04-22', 4),
    (8,  'Meena Reddy',  '9876500008', 'meena@mail.com',   'Bengaluru', '2024-07-30', 1),
    (10, 'Divya Kapoor', '9876500010', NULL,               'Mumbai',    '2025-01-03', 2);

INSERT INTO restaurants (restaurant_id, name, city, cuisine, rating, is_open) VALUES
    (1, 'Chai Point Corner',  'Bengaluru', 'Cafe',         4.3, TRUE),
    (2, 'Biryani House',      'Bengaluru', 'Hyderabadi',   4.6, TRUE),
    (3, 'Mumbai Vada Pav Co', 'Mumbai',    'Street Food',  4.1, TRUE),
    (4, 'Saravana Tiffins',   'Chennai',   'South Indian', 4.5, TRUE),
    (5, 'Delhi Darbar',       'Delhi',     'North Indian', 3.8, FALSE),  -- closed now
    (6, 'Green Bowl Salads',  'Bengaluru', 'Healthy',      NULL, TRUE);  -- new, no orders yet

INSERT INTO menu_items (item_id, restaurant_id, item_name, category, price, is_veg) VALUES
    (1,  1, 'Masala Chai',       'Drink',   30.00,  TRUE),
    (2,  1, 'Bun Maska',         'Starter', 45.00,  TRUE),
    (3,  1, 'Egg Puff',          'Starter', 35.00,  FALSE),
    (4,  2, 'Chicken Biryani',   'Main',    280.00, FALSE),
    (5,  2, 'Veg Biryani',       'Main',    220.00, TRUE),
    (6,  2, 'Mutton Biryani',    'Main',    360.00, FALSE),
    (7,  2, 'Double Ka Meetha',  'Dessert', 120.00, TRUE),
    (8,  3, 'Vada Pav',          'Starter', 25.00,  TRUE),
    (9,  3, 'Pav Bhaji',         'Main',    140.00, TRUE),
    (10, 3, 'Cutting Chai',      'Drink',   15.00,  TRUE),
    (11, 4, 'Masala Dosa',       'Main',    90.00,  TRUE),
    (12, 4, 'Idli Vada',         'Starter', 60.00,  TRUE),
    (13, 4, 'Filter Coffee',     'Drink',   35.00,  TRUE),
    (14, 4, 'Rava Kesari',       'Dessert', 50.00,  TRUE),
    (15, 5, 'Butter Chicken',    'Main',    320.00, FALSE),
    (16, 5, 'Dal Makhani',       'Main',    240.00, TRUE),
    (17, 5, 'Gulab Jamun',       'Dessert', 80.00,  TRUE),
    (18, 6, 'Quinoa Salad',      'Main',    260.00, TRUE),
    (19, 6, 'Cold Pressed Juice','Drink',   150.00, TRUE);

INSERT INTO delivery_partners (partner_id, full_name, phone, vehicle, city) VALUES
    (1, 'Ravi Kumar',   '9000000001', 'Bike',    'Bengaluru'),
    (2, 'Suresh Babu',  '9000000002', 'Scooter', 'Bengaluru'),
    (3, 'Imran Khan',   '9000000003', 'Bike',    'Mumbai'),
    (4, 'Lakshmi Devi', '9000000004', 'Scooter', 'Chennai'),
    (5, 'Manoj Yadav',  '9000000005', 'Cycle',   'Delhi'),
    (6, 'Farhan Ali',   '9000000006', 'Bike',    'Mumbai');   -- joined, no deliveries yet

INSERT INTO orders (order_id, customer_id, restaurant_id, partner_id, order_time, status, delivery_fee) VALUES
    (1,  1, 2, 1,    '2024-11-01 13:05:00', 'DELIVERED',        30.00),
    (2,  3, 1, 2,    '2024-11-01 17:40:00', 'DELIVERED',        20.00),
    (3,  2, 3, 3,    '2024-11-02 19:15:00', 'DELIVERED',        25.00),
    (4,  4, 4, 4,    '2024-11-03 08:30:00', 'DELIVERED',        20.00),
    (5,  5, 5, 5,    '2024-11-04 13:30:00', 'DELIVERED',        40.00),
    (6,  1, 1, 1,    '2024-11-05 16:45:00', 'DELIVERED',        20.00),
    (7,  5, 5, 5,    '2024-11-06 20:10:00', 'CANCELLED',        40.00),
    (8,  8, 2, 2,    '2024-11-08 21:00:00', 'DELIVERED',        30.00),
    (9,  6, 3, 3,    '2024-11-10 18:20:00', 'DELIVERED',        25.00),
    (10, 7, 4, 4,    '2024-11-12 09:10:00', 'DELIVERED',        20.00),
    (11, 1, 2, NULL, '2024-12-01 12:50:00', 'CANCELLED',        30.00),
    (12, 3, 2, 1,    '2024-12-03 20:30:00', 'DELIVERED',        30.00),
    (13, 2, 3, 3,    '2024-12-05 19:00:00', 'OUT_FOR_DELIVERY', 25.00),
    (14, 8, 1, NULL, '2024-12-06 08:15:00', 'PLACED',           20.00),
    (15, 4, 4, 4,    '2024-12-07 08:45:00', 'PREPARING',        20.00);

INSERT INTO order_items (order_id, item_id, quantity, price_at_order) VALUES
    (1,  4,  2, 280.00), (1,  7,  1, 120.00),
    (2,  1,  2, 30.00),  (2,  2,  2, 45.00),
    (3,  8,  4, 25.00),  (3,  10, 4, 15.00),
    (4,  11, 2, 90.00),  (4,  13, 2, 35.00),
    (5,  15, 2, 300.00), (5,  17, 2, 80.00),          -- Butter Chicken was on offer
    (6,  1,  1, 30.00),  (6,  3,  2, 35.00),
    (7,  15, 1, 320.00), (7,  16, 1, 240.00),
    (8,  6,  1, 360.00), (8,  5,  1, 220.00),
    (9,  9,  2, 140.00), (9,  8,  2, 25.00),
    (10, 12, 2, 60.00),  (10, 14, 1, 50.00), (10, 13, 2, 35.00),
    (11, 4,  1, 280.00),
    (12, 4,  1, 260.00), (12, 5,  1, 220.00),         -- Chicken Biryani was on offer
    (13, 9,  1, 140.00),
    (14, 1,  3, 30.00),  (14, 2,  1, 45.00),
    (15, 11, 1, 90.00);


-- =====================================================================
-- QUESTIONS
-- Write each answer in my_solutions/answers.sql with the question number.
-- No answers are given here: try first, then ask for /review-practice.
-- =====================================================================


-- ---------------------------------------------------------------------
-- EASY: one table at a time (SELECT, WHERE, ORDER BY, LIMIT, DML)
-- ---------------------------------------------------------------------

-- Q1. The new intern wants to see what the app sells. Show every column of
--     every restaurant.


-- Q2. The Bengaluru city manager wants to call local customers. Show the
--     full name and phone number of every customer who lives in Bengaluru.


-- Q3. A vegetarian customer opens the app. Show all veg menu items
--     (item name and price), cheapest first.


-- Q4. Marketing wants to send an email offer, but some customers never gave
--     an email. List the names of customers whose email is missing.
--     (Careful: does "= NULL" work?)


-- Q5. The home banner shows "Premium picks". Show the 5 most expensive menu
--     items with their price.


-- Q6. A customer types "biryani" in the search box. Show every menu item
--     whose name contains the word Biryani.


-- Q7. Finance wants all orders placed from 1 Nov 2024 to 10 Nov 2024,
--     both days fully included.
--     (Check: is order 9, placed on 10 Nov at 6:20 PM, in your answer?
--      order_time is a DATETIME, not a DATE.)


-- Q8. Support wants to see orders that are still waiting: status PLACED,
--     PREPARING or OUT_FOR_DELIVERY. Use IN.


-- Q9. A new restaurant joins: 'Tandoori Nights', Delhi, North Indian, no
--     rating yet, open. Add it (let MySQL choose the restaurant_id).


-- Q10. Chai Point Corner raised the price of Masala Chai to 35. Update it.
--      Then check: did the price_at_order of OLD chai orders change? Why not?


-- ---------------------------------------------------------------------
-- MEDIUM: grouping and joining (GROUP BY, HAVING, JOINs)
-- ---------------------------------------------------------------------

-- Q11. The operations head wants a quick health check: how many orders are
--      there in each status?


-- Q12. For each restaurant_id, show how many items are on its menu and the
--      average item price, rounded to 2 decimals.


-- Q13. The expansion team wants to know which cities have MORE than 2
--      customers. Show the city and the number of customers.


-- Q14. The support screen needs a readable order list. For every order show
--      order_id, customer name, restaurant name and status (3 tables).


-- Q15. Show the food bill of every order: order_id and the total of
--      quantity * price_at_order (do not add the delivery fee yet).


-- Q16. The partnerships team wants EVERY restaurant with its number of
--      orders, including restaurants that have never received an order
--      (they should show 0, not disappear).


-- Q17. The growth team wants to win back customers who signed up but never
--      ordered. List them.


-- Q18. Referral report: show every customer and the name of the customer
--      who invited them. If nobody invited them, show 'Direct'.
--      (Hint: join the customers table to itself.)


-- ---------------------------------------------------------------------
-- HARD: subqueries, careful joins, transactions, indexes
-- ---------------------------------------------------------------------

-- Q19. The CEO wants the top 3 customers by money spent on DELIVERED orders.
--      Money spent = food bill + delivery fee.
--      Trap: delivery_fee is stored ONCE per order. If you join order_items
--      first and then SUM(delivery_fee), an order with 3 items adds the fee
--      3 times. Make sure each fee is counted once.


-- Q20. Show the menu items that cost more than the average price of all
--      menu items. (Use a subquery for the average.)


-- Q21. The fleet manager wants EVERY delivery partner with the number of
--      DELIVERED orders they completed, highest first. Partners with no
--      deliveries must show 0.
--      Trap: putting status = 'DELIVERED' in WHERE removes the 0 rows.
--      Where else can that condition go?


-- Q22. Audit: some items were sold at an offer price. Show order_id, item
--      name, current menu price, price charged, and the difference, only
--      where the price charged was different from the menu price.
--      (Run this BEFORE Q10, or reset the data, to get the clean answer.)


-- Q23. Restaurant revenue report: for each restaurant name show the number
--      of DELIVERED orders, total food revenue from them, and the average
--      food bill per delivered order. Show only restaurants with revenue
--      above 500, highest revenue first.


-- Q24. Transaction. Rohan (customer 3) orders from Saravana Tiffins
--      (restaurant 4): 2 Masala Dosa and 1 Filter Coffee, delivery fee 20.
--      The order row and BOTH order_items rows must be saved together or not
--      at all.
--      a) Write it with START TRANSACTION ... COMMIT.
--         (Hint: LAST_INSERT_ID() gives the new order_id.)
--      b) Do it again, but use item_id 999 (does not exist) for the coffee.
--         When the error comes, run ROLLBACK and prove that no half-order was
--         left in the orders table.


-- Q25. The app is now huge, and this search is slow:
--          SELECT * FROM menu_items WHERE restaurant_id = 4 AND price < 100;
--      a) Run SHOW INDEX FROM menu_items. Surprise: MySQL already made an
--         index on restaurant_id. Why? (Hint: look at the FOREIGN KEY.)
--      b) Run EXPLAIN on the query and note the "key", "type" and "rows"
--         columns.
--      c) Create ONE index on two columns that helps this query even more.
--         Which column goes first, and why?
--      d) Run EXPLAIN again and compare. (With only 19 rows MySQL may still
--         pick the old plan; on a table with a million rows the difference
--         is huge.)


-- ---------------------------------------------------------------------
-- THINK QUESTIONS (write answers as SQL comments, no query needed)
-- ---------------------------------------------------------------------
-- T1. menu_items already has price. Why does order_items ALSO store
--     price_at_order? Does that break normalization? (Think of Q10.)
-- T2. Why is the primary key of order_items the PAIR (order_id, item_id)
--     and not a single column? What can a customer NOT do because of it?
-- T3. Try: DELETE FROM restaurants WHERE restaurant_id = 2;
--     What error do you get, and why is that error a GOOD thing?


-- =====================================================================
-- PYTHON + MYSQL TASKS
-- Setup:  pip install mysql-connector-python
--         PowerShell:  $env:DB_PASSWORD = "your_password"
-- Save each one in learning/05_mysql/my_solutions/.
-- =====================================================================
-- P1. top_customers.py
--     Connect to food_delivery_practice (read the password from the
--     DB_PASSWORD environment variable, like eCommerceDBconnection/ does),
--     run your Q19 query, and print a neat table:
--         Rank  Customer        Spent (Rs)
--         1     Aarav Sharma    ...
--     Always close the cursor and the connection, even after an error
--     (try / except / finally).
--
-- P2. menu_search.py
--     Ask the user for a maximum price and "veg only? (y/n)". Run ONE
--     parameterized query with %s placeholders and print the matching items
--     with their restaurant names. Then type  0 OR 1=1  as the price and
--     explain in a comment why your program is safe.
--
-- P3. place_order.py
--     Write place_order(customer_id, restaurant_id, items) where items is a
--     list like [(11, 2), (13, 1)] meaning (item_id, quantity).
--     - Read each item's CURRENT price from menu_items for price_at_order.
--     - Insert the order and all its order_items in ONE transaction:
--       conn.commit() at the end, conn.rollback() if anything fails.
--     - Refuse items that belong to a different restaurant.
--     - Return the new order_id and print the bill (items, fee, total).
