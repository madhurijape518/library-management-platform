
from database.db import db
from datetime import datetime
from psycopg2 import IntegrityError


class LibraryService:
    """Encapsulates enterprise business rules for the library system."""

    @staticmethod
    def add_user(user_id, name, email, role="Student"):
        if not user_id or not name or not email:
            raise ValueError(
                "All user fields (user_id, name, email) are mandatory."
            )

        if db.testing:
            if user_id in db.users:
                raise ValueError(
                    f"User with ID '{user_id}' already exists."
                )

            user_record = {
                "user_id": user_id,
                "name": name,
                "email": email,
                "role": role,
                "active_loans": 0
            }
            db.users[user_id] = user_record
            return user_record

        try:
            with db.get_connection() as conn:
                with conn.cursor() as cur:
                    cur.execute(
                        """
                        INSERT INTO users
                        (user_id, name, email, role, active_loans)
                        VALUES (%s, %s, %s, %s, 0)
                        RETURNING user_id, name, email, role, active_loans
                        """,
                        (user_id, name, email, role)
                    )
                    row = cur.fetchone()

            return dict(zip(
                ["user_id", "name", "email", "role", "active_loans"],
                row
            ))
        except IntegrityError:
            raise ValueError(
                f"User ID '{user_id}' or email '{email}' already exists."
            )

    @staticmethod
    def get_user(user_id):
        if db.testing:
            return db.users.get(user_id)

        with db.get_connection() as conn:
            with conn.cursor() as cur:
                cur.execute(
                    "SELECT user_id, name, email, role, active_loans "
                    "FROM users WHERE user_id = %s",
                    (user_id,)
                )
                row = cur.fetchone()

        if not row:
            return None

        return dict(zip(
            ["user_id", "name", "email", "role", "active_loans"],
            row
        ))

    @staticmethod
    def list_users():
        if db.testing:
            users = list(db.users.values())
        else:
            with db.get_connection() as conn:
                with conn.cursor() as cur:
                    cur.execute(
                        "SELECT user_id, name, email, role, active_loans "
                        "FROM users ORDER BY user_id"
                    )
                    rows = cur.fetchall()

            users = [
                dict(zip(
                    ["user_id", "name", "email", "role", "active_loans"],
                    row
                ))
                for row in rows
            ]

        return users

    @staticmethod
    def delete_user(user_id):
        if db.testing:
            user = db.users.get(user_id)
            if not user:
                raise ValueError(f"User '{user_id}' not found.")
            if user["active_loans"] > 0:
                raise ValueError(
                    f"Cannot delete user '{user_id}' with active book loans."
                )
            del db.users[user_id]
            return True

        with db.get_connection() as conn:
            with conn.cursor() as cur:
                cur.execute(
                    "SELECT active_loans FROM users WHERE user_id = %s",
                    (user_id,)
                )
                user = cur.fetchone()

                if not user:
                    raise ValueError(f"User '{user_id}' not found.")

                if user[0] > 0:
                    raise ValueError(
                        f"Cannot delete user '{user_id}' "
                        "with active book loans."
                    )

                cur.execute(
                    "DELETE FROM users WHERE user_id = %s",
                    (user_id,)
                )

        return True

    @staticmethod
    def add_book(book_id, title, author, isbn, total_copies=1):
        if not book_id or not title or not author or not isbn:
            raise ValueError(
                "All book fields (book_id, title, author, isbn) are mandatory."
            )
        if total_copies < 1:
            raise ValueError("Total copies must be at least 1.")

        if db.testing:
            if book_id in db.books:
                raise ValueError(
                    f"Book with ID '{book_id}' already exists."
                )

            book_record = {
                "book_id": book_id,
                "title": title,
                "author": author,
                "isbn": isbn,
                "total_copies": total_copies,
                "available_copies": total_copies
            }
            db.books[book_id] = book_record
            return book_record

        try:
            with db.get_connection() as conn:
                with conn.cursor() as cur:
                    cur.execute(
                        """
                        INSERT INTO books
                        (book_id, title, author, isbn,
                         total_copies, available_copies)
                        VALUES (%s, %s, %s, %s, %s, %s)
                        RETURNING book_id, title, author, isbn,
                                  total_copies, available_copies
                        """,
                        (
                            book_id, title, author, isbn,
                            total_copies, total_copies
                        )
                    )
                    row = cur.fetchone()

            return dict(zip(
                [
                    "book_id", "title", "author", "isbn",
                    "total_copies", "available_copies"
                ],
                row
            ))
        except IntegrityError:
            raise ValueError(
                f"Book with ID '{book_id}' already exists."
            )

    @staticmethod
    def get_book(book_id):
        if db.testing:
            return db.books.get(book_id)

        with db.get_connection() as conn:
            with conn.cursor() as cur:
                cur.execute(
                    """
                    SELECT book_id, title, author, isbn,
                           total_copies, available_copies
                    FROM books WHERE book_id = %s
                    """,
                    (book_id,)
                )
                row = cur.fetchone()

        if not row:
            return None

        return dict(zip(
            [
                "book_id", "title", "author", "isbn",
                "total_copies", "available_copies"
            ],
            row
        ))

    @staticmethod
    def search_books(query=""):
        if db.testing:
            q = query.lower().strip()
            if not q:
                return list(db.books.values())

            return [
                book for book in db.books.values()
                if q in book["title"].lower()
                or q in book["author"].lower()
                or q in book["isbn"].lower()
            ]

        with db.get_connection() as conn:
            with conn.cursor() as cur:
                cur.execute(
                    """
                    SELECT book_id, title, author, isbn,
                           total_copies, available_copies
                    FROM books
                    WHERE title ILIKE %s
                       OR author ILIKE %s
                       OR isbn ILIKE %s
                    ORDER BY book_id
                    """,
                    (f"%{query.strip()}%",) * 3
                )
                rows = cur.fetchall()

        return [
            dict(zip(
                [
                    "book_id", "title", "author", "isbn",
                    "total_copies", "available_copies"
                ],
                row
            ))
            for row in rows
        ]

    @staticmethod
    def borrow_book(user_id, book_id):
        if db.testing:
            user = db.users.get(user_id)
            if not user:
                raise ValueError(f"User '{user_id}' not registered.")

            book = db.books.get(book_id)
            if not book:
                raise ValueError(
                    f"Book '{book_id}' not found in catalog."
                )

            max_quota = 5 if user["role"] == "Faculty" else 3
            if user["active_loans"] >= max_quota:
                raise ValueError(
                    f"User loan quota exceeded (Max: {max_quota})."
                )

            if book["available_copies"] <= 0:
                raise ValueError(
                    f"Book '{book['title']}' is currently out of stock."
                )

            book["available_copies"] -= 1
            user["active_loans"] += 1

            loan_record = {
                "loan_id": f"L-{len(db.loans) + 1:04d}",
                "user_id": user_id,
                "book_id": book_id,
                "borrowed_at": datetime.utcnow().isoformat(),
                "status": "ACTIVE"
            }
            db.loans.append(loan_record)
            return loan_record

        with db.get_connection() as conn:
            with conn.cursor() as cur:
                cur.execute(
                    "SELECT role, active_loans FROM users "
                    "WHERE user_id = %s FOR UPDATE",
                    (user_id,)
                )
                user = cur.fetchone()

                if not user:
                    raise ValueError(
                        f"User '{user_id}' not registered."
                    )

                cur.execute(
                    "SELECT title, available_copies FROM books "
                    "WHERE book_id = %s FOR UPDATE",
                    (book_id,)
                )
                book = cur.fetchone()

                if not book:
                    raise ValueError(
                        f"Book '{book_id}' not found in catalog."
                    )

                max_quota = 5 if user[0] == "Faculty" else 3
                if user[1] >= max_quota:
                    raise ValueError(
                        f"User loan quota exceeded (Max: {max_quota})."
                    )

                if book[1] <= 0:
                    raise ValueError(
                        f"Book '{book[0]}' is currently out of stock."
                    )

                cur.execute(
                    "UPDATE books SET available_copies = "
                    "available_copies - 1 WHERE book_id = %s",
                    (book_id,)
                )
                cur.execute(
                    "UPDATE users SET active_loans = "
                    "active_loans + 1 WHERE user_id = %s",
                    (user_id,)
                )
                cur.execute(
                    """
                    INSERT INTO loans
                    (loan_id, user_id, book_id, borrowed_at, status)
                    VALUES (
                        'L-' || LPAD(NEXTVAL('loan_id_seq')::TEXT, 4, '0'),
                        %s, %s, %s, 'ACTIVE'
                    )
                    RETURNING loan_id, user_id, book_id, borrowed_at, status
                    """,
                    (user_id, book_id, datetime.utcnow())
                )
                row = cur.fetchone()

        return dict(zip(
            ["loan_id", "user_id", "book_id", "borrowed_at", "status"],
            row
        ))

    @staticmethod
    def return_book(user_id, book_id):
        if db.testing:
            user = db.users.get(user_id)
            book = db.books.get(book_id)

            if not user or not book:
                raise ValueError("Invalid user or book ID.")

            active_loan = None
            for loan in db.loans:
                if (
                    loan["user_id"] == user_id
                    and loan["book_id"] == book_id
                    and loan["status"] == "ACTIVE"
                ):
                    active_loan = loan
                    break

            if not active_loan:
                raise ValueError(
                    f"No active loan found for user '{user_id}' "
                    f"and book '{book_id}'."
                )

            active_loan["status"] = "RETURNED"
            active_loan["returned_at"] = datetime.utcnow().isoformat()
            book["available_copies"] += 1
            user["active_loans"] -= 1
            return active_loan

        with db.get_connection() as conn:
            with conn.cursor() as cur:
                cur.execute(
                    "SELECT user_id FROM users "
                    "WHERE user_id = %s FOR UPDATE",
                    (user_id,)
                )
                if not cur.fetchone():
                    raise ValueError("Invalid user or book ID.")

                cur.execute(
                    "SELECT book_id FROM books "
                    "WHERE book_id = %s FOR UPDATE",
                    (book_id,)
                )
                if not cur.fetchone():
                    raise ValueError("Invalid user or book ID.")

                cur.execute(
                    """
                    SELECT loan_id FROM loans
                    WHERE user_id = %s AND book_id = %s
                      AND status = 'ACTIVE'
                    ORDER BY borrowed_at
                    LIMIT 1 FOR UPDATE
                    """,
                    (user_id, book_id)
                )
                loan = cur.fetchone()

                if not loan:
                    raise ValueError(
                        f"No active loan found for user '{user_id}' "
                        f"and book '{book_id}'."
                    )

                cur.execute(
                    """
                    UPDATE loans SET status = 'RETURNED',
                    returned_at = %s WHERE loan_id = %s
                    RETURNING loan_id, user_id, book_id,
                              borrowed_at, returned_at, status
                    """,
                    (datetime.utcnow(), loan[0])
                )
                row = cur.fetchone()

                cur.execute(
                    "UPDATE books SET available_copies = "
                    "available_copies + 1 WHERE book_id = %s",
                    (book_id,)
                )
                cur.execute(
                    "UPDATE users SET active_loans = "
                    "active_loans - 1 WHERE user_id = %s",
                    (user_id,)
                )

        return dict(zip(
            [
                "loan_id", "user_id", "book_id",
                "borrowed_at", "returned_at", "status"
            ],
            row
        ))

    @staticmethod
    def list_loans():
        if db.testing:
            loans = db.loans
        else:
            with db.get_connection() as conn:
                with conn.cursor() as cur:
                    cur.execute(
                        """
                        SELECT loan_id, user_id, book_id,
                               borrowed_at, returned_at, status
                        FROM loans ORDER BY borrowed_at DESC
                        """
                    )
                    rows = cur.fetchall()

            loans = [
                dict(zip(
                    [
                        "loan_id", "user_id", "book_id",
                        "borrowed_at", "returned_at", "status"
                    ],
                    row
                ))
                for row in rows
            ]

        return loans
