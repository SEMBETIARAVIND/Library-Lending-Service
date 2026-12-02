
from fastapi import FastAPI, HTTPException
from pydantic import BaseModel

from store import BookRepository, LoanRepository
from library_service import LibraryService
from seed_data import seed_library

from exceptions import (
    NoCopyAvailableError,
    LoanNotFoundError,
    LoanAlreadyReturnedError
)


class CheckoutRequest(BaseModel):
    isbn: str
    borrower_name: str


def create_app():

    app = FastAPI(title="ShelfSpace Library API")

    book_repo = BookRepository()
    loan_repo = LoanRepository()

    seed_library(book_repo)

    service = LibraryService(book_repo, loan_repo)

    @app.post("/checkout")
    def checkout(request: CheckoutRequest):

        try:
            loan = service.checkout(
                request.isbn,
                request.borrower_name
            )

            return {
                "message": "Book checked out successfully",
                "loan_id": loan.loan_id,
                "book_title": loan.copy.book.title,
                "borrower_name": loan.borrower_name,
                "due_date": loan.due_date.isoformat()
            }

        except NoCopyAvailableError as error:
            raise HTTPException(
                status_code=409,
                detail=str(error)
            )

    @app.post("/return/{loan_id}")
    def return_book(loan_id: str):

        try:
            loan = service.return_copy(loan_id)

            return {
                "message": "Book returned successfully",
                "loan_id": loan.loan_id
            }

        except LoanNotFoundError as error:
            raise HTTPException(
                status_code=404,
                detail=str(error)
            )

        except LoanAlreadyReturnedError as error:
            raise HTTPException(
                status_code=409,
                detail=str(error)
            )

    @app.get("/books")
    def get_books():

        return [
            {
                "title": book.title,
                "author": book.author,
                "isbn": book.isbn
            }
            for book in book_repo.list()
        ]

    @app.get("/loans/{loan_id}")
    def get_loan(loan_id: str):

        loan = loan_repo.get(loan_id)

        if loan is None:
            raise HTTPException(
                status_code=404,
                detail=f"Loan not found: {loan_id}"
            )

        return {
            "loan_id": loan.loan_id,
            "book_title": loan.copy.book.title,
            "borrower_name": loan.borrower_name,
            "due_date": loan.due_date.isoformat(),
            "returned": loan.returned
        }

    @app.get("/books/search")
    def search_books(q: str):

        results = service.search_books(q)

        return [
            {
                "title": book.title,
                "author": book.author,
                "isbn": book.isbn,
                "score": score
            }
            for book, score in results
        ]

    return app


app = create_app()
