import pytest
from database.db import db
from app.services.library_service import LibraryService


@pytest.fixture(autouse=True)
def run_around_tests():
    db.reset()
    yield
    db.reset()


def test_add_book_success():
    book = LibraryService.add_book(
        "B100", "Python Programming", "John Smith", "1234567890", 4
    )
    assert book["book_id"] == "B100"
    assert book["title"] == "Python Programming"
    assert book["total_copies"] == 4
    assert book["available_copies"] == 4


def test_add_duplicate_book_raises_error():
    with pytest.raises(ValueError, match="already exists"):
        LibraryService.add_book(
            "B001", "Duplicate Book", "Author", "1111111111"
        )


def test_add_book_with_invalid_copies_raises_error():
    with pytest.raises(ValueError, match="at least 1"):
        LibraryService.add_book(
            "B100", "Invalid Book", "Author", "2222222222", 0
        )


def test_get_book_success():
    book = LibraryService.get_book("B001")
    assert book["title"] == "Cloud Native DevOps Architecture"


def test_search_books_success():
    results = LibraryService.search_books("Cloud Native")
    assert len(results) == 1
    assert results[0]["book_id"] == "B001"
