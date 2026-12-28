CREATE SEQUENCE IF NOT EXISTS loan_id_seq START WITH 1;
CREATE TABLE IF NOT EXISTS users (
    user_id VARCHAR(20) PRIMARY KEY,
    name VARCHAR(100) NOT NULL,
    email VARCHAR(150) NOT NULL UNIQUE,
    role VARCHAR(20) NOT NULL DEFAULT 'Student',
    active_loans INTEGER NOT NULL DEFAULT 0
);

CREATE TABLE IF NOT EXISTS books (
    book_id VARCHAR(20) PRIMARY KEY,
    title VARCHAR(200) NOT NULL,
    author VARCHAR(150) NOT NULL,
    isbn VARCHAR(30) NOT NULL,
    total_copies INTEGER NOT NULL CHECK (total_copies >= 1),
    available_copies INTEGER NOT NULL CHECK (
        available_copies >= 0
        AND available_copies <= total_copies
    )
);

CREATE TABLE IF NOT EXISTS loans (
    loan_id VARCHAR(30) PRIMARY KEY,
    user_id VARCHAR(20) NOT NULL REFERENCES users(user_id),
    book_id VARCHAR(20) NOT NULL REFERENCES books(book_id),
    borrowed_at TIMESTAMP NOT NULL,
    returned_at TIMESTAMP,
    status VARCHAR(20) NOT NULL CHECK (
        status IN ('ACTIVE', 'RETURNED')
    )
);

CREATE INDEX IF NOT EXISTS idx_loans_user_id
    ON loans(user_id);

CREATE INDEX IF NOT EXISTS idx_loans_book_id
    ON loans(book_id);

CREATE INDEX IF NOT EXISTS idx_loans_status
    ON loans(status);
