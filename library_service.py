
from models import Loan
from datetime import date, timedelta
from uuid import uuid4

from exceptions import (
    NoCopyAvailableError,
    LoanNotFoundError,
    LoanAlreadyReturnedError
)


class LibraryService:

    def __init__(self, book_repository, loan_repository):
        self.book_repository = book_repository
        self.loan_repository = loan_repository

    def search_books(self, query):
        query = query.lower().strip()
        results = []

        for book in self.book_repository.list():
            title = book.title.lower()
            author = book.author.lower()

            score = 0

            if title == query:
                score += 10
            elif query in title:
                score += 5

            if query in author:
                score += 3

            if score > 0:
                results.append((book, score))

        results.sort(key=lambda item: item[1], reverse=True)

        return results[:10]

    def checkout(self, isbn, borrower_name):

        book = self.book_repository.get(isbn)

        if book is None:
            raise NoCopyAvailableError(
                f"No book found with ISBN: {isbn}"
            )

        copies = self.book_repository.list_copies(isbn)

        available_copy = None

        for copy in copies:
            if copy.is_available:
                available_copy = copy
                break

        if available_copy is None:
            raise NoCopyAvailableError(
                f"No available copies for: {book.title}"
            )

        available_copy.is_available = False

        loan = self._create_loan(
            available_copy,
            borrower_name
        )

        self.loan_repository.add(loan)

        return loan

    def _create_loan(self, copy, borrower_name):

        return Loan(
            loan_id=str(uuid4()),
            copy=copy,
            borrower_name=borrower_name,
            due_date=date.today() + timedelta(days=14)
        )

    def return_copy(self, loan_id):

        loan = self.loan_repository.get(loan_id)

        if loan is None:
            raise LoanNotFoundError(
                f"Loan not found: {loan_id}"
            )

        if loan.returned:
            raise LoanAlreadyReturnedError(
                f"Loan {loan_id} has already been returned"
            )

        loan.returned = True
        loan.copy.is_available = True

        return loan
