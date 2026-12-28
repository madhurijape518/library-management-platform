import os
import psycopg2
from contextlib import contextmanager


class Database:
    """Database connection manager for the Library Platform."""

    def __init__(self):
        self.testing = os.getenv("TESTING", "").lower() == "true"

        if self.testing:
            self.users = {}
            self.books = {}
            self.loans = []
            self.reset()

    @contextmanager
    def get_connection(self):
        """Create and manage a PostgreSQL connection."""
        if self.testing:
            raise RuntimeError(
                "PostgreSQL connection is disabled in test mode."
            )

        connection = psycopg2.connect(
            host=os.getenv("DB_HOST", "postgres-service"),
            port=os.getenv("DB_PORT", "5432"),
            database=os.getenv("DB_NAME", "library_db"),
            user=os.getenv("DB_USER", ""),
            password=os.getenv("DB_PASSWORD", "")
        )

        try:
            yield connection
            connection.commit()
        except Exception:
            connection.rollback()
            raise
        finally:
            connection.close()

    def reset(self):
        """Reset only the in-memory test database."""
        if not self.testing:
            raise RuntimeError(
                "Reset is allowed only in test mode."
            )

        self.users.clear()
        self.books.clear()
        self.loans.clear()

        self.users.update({
            "U101": {
                "user_id": "U101",
                "name": "Alice Johnson",
                "email": "alice@university.edu",
                "role": "Student",
                "active_loans": 0
            },
            "U102": {
                "user_id": "U102",
                "name": "Dr. Robert Smith",
                "email": "robert.smith@university.edu",
                "role": "Faculty",
                "active_loans": 0
            }
        })

        self.books.update({
            "B001": {
                "book_id": "B001",
                "title": "Cloud Native DevOps Architecture",
                "author": "Linus Torvalds",
                "isbn": "978-0134685991",
                "total_copies": 5,
                "available_copies": 5
            },
            "B002": {
                "book_id": "B002",
                "title": "Continuous Delivery Principles",
                "author": "Jez Humble & David Farley",
                "isbn": "978-0321601919",
                "total_copies": 3,
                "available_copies": 3
            }
        })


db = Database()
