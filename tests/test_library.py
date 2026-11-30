
import pytest
from datetime import date, timedelta

from models import Book, Copy
from store import BookRepository, LoanRepository
from library_service import LibraryService
from exceptions import (
    NoCopyAvailableError,
    LoanAlreadyReturnedError
)


@pytest.fixture
def library():

    book_repo = BookRepository()
    loan_repo = LoanRepository()

    book = Book(
        title="Python Programming",
        author="John Smith",
        isbn="12345"
    )

    copy1 = Copy("C001", book)
    copy2 = Copy("C002", book)

    book_repo.add(book)
    book_repo.add_copy(copy1)
    book_repo.add_copy(copy2)

    service = LibraryService(book_repo, loan_repo)

    return service, copy1, copy2


def test_successful_checkout(library):

    service, copy1, copy2 = library

    loan = service.checkout("12345", "Aravind")

    assert loan.borrower_name == "Aravind"
    assert loan.copy == copy1
    assert loan.due_date == date.today() + timedelta(days=14)
    assert copy1.is_available is False


def test_checkout_when_no_copies_available(library):

    service, copy1, copy2 = library

    service.checkout("12345", "Aravind")
    service.checkout("12345", "Rahul")

    with pytest.raises(NoCopyAvailableError):
        service.checkout("12345", "Kiran")


def test_successful_return(library):

    service, copy1, copy2 = library

    loan = service.checkout("12345", "Aravind")

    service.return_copy(loan.loan_id)

    assert loan.returned is True
    assert copy1.is_available is True


def test_return_already_returned_loan(library):

    service, copy1, copy2 = library

    loan = service.checkout("12345", "Aravind")

    service.return_copy(loan.loan_id)

    with pytest.raises(LoanAlreadyReturnedError):
        service.return_copy(loan.loan_id)
