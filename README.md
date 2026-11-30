
# ShelfSpace - Library Lending Service

ShelfSpace is a simple Python-based library lending service that manages books, physical copies, and borrowing records.

## Features

- Book and copy management
- In-memory book and loan repositories
- Checkout available books
- Automatic 14-day loan due date
- Return borrowed books
- Prevent checkout when no copies are available
- Prevent duplicate loan returns
- Unit testing with pytest

## Project Structure

```text
ShelfSpace/
│
├── models.py
├── store.py
├── library_service.py
├── exceptions.py
├── requirements.txt
├── README.md
│
└── tests/
    └── test_library.py
```

## Technologies Used

- Python
- Object-Oriented Programming
- Dataclasses
- Pytest
- In-memory storage using dictionaries

## Installation

Clone the repository:

```bash
git clone YOUR_GITHUB_REPOSITORY_URL
```

Install dependencies:

```bash
pip install -r requirements.txt
```

## Run Tests

```bash
python -m pytest -v
```

## Learning Outcomes

- Understanding layered architecture
- Separating business logic from storage
- Implementing repository patterns
- Handling custom exceptions
- Writing unit tests using pytest

## Author

Aravind
