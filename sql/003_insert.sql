INSERT INTO role (role_name) VALUES
('Admin'),
('operator'),
('Customer');

INSERT INTO users (user_name, user_mobile, user_password, role_id) VALUES
('Ranganath', 73966895598, 'ranganath', 1),
('Ranga', 9866895598, 'ranga', 2),
('Jeevitha', 7032614086, 'jeevitha', 3),
('Hetvik', 5555555555, 'hetvik', 3);

INSERT INTO product (product_name, product_quantity, product_price) VALUES
('Apple', 100, 20.0),
('Banana', 100, 10.00),
('Orange', 100, 20.00),
('Watermelon', 100, 100.00);

INSERT INTO bill (total_amount, customer_id, customer_product_id, customer_product_quantity, customer_product_price) VALUES
(100.00, 3, 1, 5, 10.00),
(40.00, 3, 2, 2, 20.00),
(25.00, 3, 3, 5, 5.00);
