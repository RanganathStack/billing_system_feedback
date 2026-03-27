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

DO $$
BEGIN
    IF EXISTS (
        SELECT 1
        FROM information_schema.columns
        WHERE table_name = 'feedback' AND column_name = 'review_comments'
    ) AND NOT EXISTS (
        SELECT 1
        FROM information_schema.columns
        WHERE table_name = 'feedback' AND column_name = 'comments'
    ) THEN
        ALTER TABLE feedback RENAME COLUMN review_comments TO comments;
    END IF;
END $$;

ALTER TABLE feedback
    ADD COLUMN IF NOT EXISTS customer_id INT,
    ADD COLUMN IF NOT EXISTS bill_id INT,
    ADD COLUMN IF NOT EXISTS rating INT,
    ADD COLUMN IF NOT EXISTS comments TEXT,
    ADD COLUMN IF NOT EXISTS created_date TIMESTAMP DEFAULT TIMEZONE('UTC', CURRENT_TIMESTAMP),
    ADD COLUMN IF NOT EXISTS updated_date TIMESTAMP DEFAULT TIMEZONE('UTC', CURRENT_TIMESTAMP);

UPDATE feedback f
SET customer_id = b.customer_id
FROM bill b
WHERE f.bill_id = b.bill_id
  AND f.customer_id IS NULL;

DO $$
BEGIN
    IF EXISTS (
        SELECT 1
        FROM information_schema.columns
        WHERE table_name = 'feedback' AND column_name = 'rating'
    ) THEN
        ALTER TABLE feedback
        ALTER COLUMN rating TYPE INT USING rating::INT;
    END IF;
END $$;

DO $$
BEGIN
    IF EXISTS (
        SELECT 1
        FROM information_schema.columns
        WHERE table_name = 'feedback' AND column_name = 'bill_id'
    ) THEN
        ALTER TABLE feedback
        ALTER COLUMN bill_id DROP NOT NULL;
    END IF;
END $$;

DO $$
BEGIN
    IF NOT EXISTS (
        SELECT 1
        FROM pg_constraint
        WHERE conname = 'fk_feedback_customer'
    ) THEN
        ALTER TABLE feedback
        ADD CONSTRAINT fk_feedback_customer FOREIGN KEY (customer_id) REFERENCES users(user_id);
    END IF;

    IF NOT EXISTS (
        SELECT 1
        FROM pg_constraint
        WHERE conname = 'fk_feedback_bill'
    ) THEN
        ALTER TABLE feedback
        ADD CONSTRAINT fk_feedback_bill FOREIGN KEY (bill_id) REFERENCES bill(bill_id);
    END IF;
END $$;
