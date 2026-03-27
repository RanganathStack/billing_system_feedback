CREATE TABLE IF NOT EXISTS role(
    role_id SERIAL PRIMARY KEY,
    role_name varchar(100) NOT NULL UNIQUE,
    created_date TIMESTAMP DEFAULT TIMEZONE('UTC', CURRENT_TIMESTAMP),
    updated_date TIMESTAMP DEFAULT TIMEZONE('UTC', CURRENT_TIMESTAMP)
);
CREATE TABLE IF NOT EXISTS users(
    user_id SERIAL PRIMARY KEY,
    user_name VARCHAR(100) NOT NULL,
    user_mobile BIGINT NOT NULL UNIQUE,
    user_password VARCHAR(100) NOT NULL,
    created_date TIMESTAMP DEFAULT TIMEZONE('UTC', CURRENT_TIMESTAMP),
    updated_date TIMESTAMP DEFAULT TIMEZONE('UTC', CURRENT_TIMESTAMP),
    role_id INT NOT NULL,
    FOREIGN KEY (role_id) REFERENCES role(role_id)
);
CREATE TABLE IF NOT EXISTS product (
    product_id SERIAL PRIMARY KEY,
    product_name VARCHAR(100) NOT NULL UNIQUE,
    product_quantity INT NOT NULL,
    product_price INT NOT NULL,
    created_date TIMESTAMP DEFAULT TIMEZONE('UTC', CURRENT_TIMESTAMP),
    updated_date TIMESTAMP DEFAULT TIMEZONE('UTC', CURRENT_TIMESTAMP)
);
CREATE TABLE IF NOT EXISTS bill (
    bill_id SERIAL PRIMARY KEY,
    customer_id INT NOT NULL,
    total_amount NUMERIC(10, 2) NOT NULL,
    created_date TIMESTAMP DEFAULT TIMEZONE('UTC', CURRENT_TIMESTAMP),
    updated_date TIMESTAMP DEFAULT TIMEZONE('UTC', CURRENT_TIMESTAMP),
    CONSTRAINT fk_customer FOREIGN KEY (customer_id) REFERENCES users(user_id)
);
CREATE TABLE IF NOT EXISTS bill_items (
    bill_item_id SERIAL PRIMARY KEY,
    bill_id INT NOT NULL,
    product_id INT NOT NULL,
    quantity INT NOT NULL,
    price NUMERIC(10, 2) NOT NULL,
    created_date TIMESTAMP DEFAULT TIMEZONE('UTC', CURRENT_TIMESTAMP),
    updated_date TIMESTAMP DEFAULT TIMEZONE('UTC', CURRENT_TIMESTAMP),
    CONSTRAINT fk_bill FOREIGN KEY (bill_id) REFERENCES bill(bill_id),
    CONSTRAINT fk_product FOREIGN KEY (product_id) REFERENCES product(product_id),
    UNIQUE (bill_id, product_id)
);
CREATE TABLE IF NOT EXISTS feedback (
    feedback_id SERIAL PRIMARY KEY,
    customer_id INT NOT NULL,
    bill_id INT NULL,
    rating INT NOT NULL CHECK (rating BETWEEN 1 AND 5),
    comments TEXT NOT NULL,
    created_date TIMESTAMP DEFAULT TIMEZONE('UTC', CURRENT_TIMESTAMP),
    updated_date TIMESTAMP DEFAULT TIMEZONE('UTC', CURRENT_TIMESTAMP),
    CONSTRAINT fk_feedback_customer FOREIGN KEY (customer_id) REFERENCES users(user_id),
    CONSTRAINT fk_feedback_bill FOREIGN KEY (bill_id) REFERENCES bill(bill_id),
    UNIQUE (customer_id, bill_id)
);
