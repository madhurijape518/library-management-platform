BEGIN;

INSERT INTO users (
    user_id, name, email, role, active_loans
)
VALUES
(
    'U101',
    'Alice Johnson',
    'alice@university.edu',
    'Student',
    0
),
(
    'U102',
    'Dr. Robert Smith',
    'robert.smith@university.edu',
    'Faculty',
    0
),
(
    'U103',
    'Rahul Patil',
    'rahul.test@example.com',
    'Student',
    0
)
ON CONFLICT (user_id) DO NOTHING;

INSERT INTO books (
    book_id, title, author, isbn,
    total_copies, available_copies
)
VALUES
(
    'B001',
    'Cloud Native DevOps Architecture',
    'Linus Torvalds',
    '978-0134685991',
    5,
    5
),
(
    'B002',
    'Continuous Delivery Principles',
    'Jez Humble & David Farley',
    '978-0321601919',
    3,
    3
),
(
    'B003',
    'Python for DevOps',
    'Noah Gift',
    '9781234567890',
    4,
    4
)
ON CONFLICT (book_id) DO NOTHING;

COMMIT;
