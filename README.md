# ShelfSpace - Library Lending Service

ShelfSpace is a Python-based library lending service that manages books, physical copies, and borrowing records. It provides book checkout and return functionality, along with a REST API and a relevance-based book search feature.

## Features

- Book and physical copy management
- In-memory book and loan repositories
- Checkout available books
- Automatic 14-day loan due date
- Return borrowed books
- Prevent checkout when no copies are available
- Prevent duplicate loan returns
- REST API built with FastAPI
- Search books by title and author
- Relevance-based search ranking
- Seed data containing 20 varied books
- Unit and API testing with pytest

## Project Structure

```text
ShelfSpace/
│
├── models.py
├── store.py
├── library_service.py
├── exceptions.py
├── main.py
├── seed_data.py
├── requirements.txt
├── README.md
│
└── tests/
    ├── test_library.py
    └── test_api.py
```

## Technologies Used

- Python
- FastAPI
- Uvicorn
- Object-Oriented Programming
- Dataclasses
- Pytest
- HTTPX
- In-memory storage using dictionaries

## Installation

Clone the repository:

```bash
git clone https://github.com/SEMBETIARAVIND/Library-Lending-Service.git
cd Library-Lending-Service
```

Install dependencies:

```bash
pip install -r requirements.txt
```

## Running the API

Start the FastAPI server:

```bash
python -m uvicorn main:app --reload
```

The API will be available at:

```text
http://127.0.0.1:8000
```

Interactive API documentation (Swagger UI):

```text
http://127.0.0.1:8000/docs
```

## API Endpoints

| Method | Endpoint | Description |
|---|---|---|
| POST | `/checkout` | Check out an available book |
| POST | `/return/{loan_id}` | Return a borrowed book |
| GET | `/books` | Retrieve all books |
| GET | `/loans/{loan_id}` | Retrieve loan details |
| GET | `/books/search?q=Python` | Search books by title or author |

### Example Checkout Request

```json
{
  "isbn": "1001",
  "borrower_name": "Aravind"
}
```

### Search and Ranking

The search feature uses case-insensitive matching and assigns relevance scores:

- Exact title match: +10 points
- Partial title match: +5 points
- Author name match: +3 points

Results are sorted by descending relevance score, and a maximum of 10 results are returned.

Example:

```text
GET /books/search?q=Python
```

An exact title match such as `Python` receives a higher score than partial title matches such as `Python Programming`.

## Error Handling

- HTTP 409 Conflict: No available copies for checkout.
- HTTP 404 Not Found: Requested loan does not exist.
- HTTP 409 Conflict: Loan has already been returned.

## Running Tests

Run all unit and API tests:

```bash
python -m pytest -v
```

The project currently includes 9 passing tests covering library operations, API endpoints, error handling, and search ranking.

## Learning Outcomes

- Understanding layered architecture
- Separating business logic from storage
- Implementing repository patterns
- Handling custom exceptions
- Building REST APIs using FastAPI
- Implementing relevance-based search ranking
- Using sorting and string matching
- Writing unit and API tests using pytest

## Author

Aravind