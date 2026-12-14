class Book:
    def __init__(self, name, id):
        self.name = name
        self.id = id
        self.borrowed = False

class Library:
    _instance = None

    def __new__(cls):
        if cls._instance is None:
            cls._instance = super().__new__(cls)
        return cls._instance

    books = []

    def add_book(cls, *books):
        for book in books:
            cls.books.append(book)

    def borrow_book(cls, book_id):
        for book in cls.books:
            if book.id == book_id and not book.borrowed:
                book.borrowed = True
                return f"Book '{book.name}' borrowed successfully."
        return "Book not available."

l1 = Library()

l1.add_book(Book("Book 1", 1), Book("Book 2", 2))
print(l1.borrow_book(1))  # Book 'Book 1' borrowed successfully.
