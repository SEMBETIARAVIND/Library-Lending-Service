
from models import Book, Copy


def seed_library(book_repository):

    books = [
        ("Python", "John Smith", "1001"),
        ("Python Programming", "Mark Lee", "1002"),
        ("Learning Python", "David Brown", "1003"),
        ("Python Basics", "John Miller", "1004"),
        ("Advanced Python", "Sarah Wilson", "1005"),
        ("Java Programming", "James Gosling", "1006"),
        ("Java Basics", "Robert Martin", "1007"),
        ("Effective Java", "Joshua Bloch", "1008"),
        ("C Programming", "Dennis Ritchie", "1009"),
        ("C++ Programming", "Bjarne Stroustrup", "1010"),
        ("Data Structures", "Mark Allen", "1011"),
        ("Algorithms", "Thomas Cormen", "1012"),
        ("Database Systems", "Abraham Silberschatz", "1013"),
        ("SQL Fundamentals", "John Smith", "1014"),
        ("Web Development", "Jon Duckett", "1015"),
        ("Learning Java", "David Brown", "1016"),
        ("Python for Beginners", "Sarah Wilson", "1017"),
        ("Machine Learning", "Tom Mitchell", "1018"),
        ("Artificial Intelligence", "Stuart Russell", "1019"),
        ("Clean Code", "Robert Martin", "1020")
    ]

    for index, (title, author, isbn) in enumerate(books, start=1):

        book = Book(
            title=title,
            author=author,
            isbn=isbn
        )

        copy = Copy(
            copy_id=f"C{index:03d}",
            book=book
        )

        book_repository.add(book)
        book_repository.add_copy(copy)
