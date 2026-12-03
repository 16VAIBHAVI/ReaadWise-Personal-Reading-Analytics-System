
from dataclasses import dataclass, field
from datetime import date
from typing import List


# IMMUTABLE MODEL: Author
@dataclass(frozen=True)
class Author:
    name: str


# IMMUTABLE MODEL: Genre
@dataclass(frozen=True)
class Genre:
    name: str


# READING SESSION MODEL
@dataclass
class ReadingSession:
    session_date: date
    pages_read: int
    reading_minutes: int


# BOOK MODEL
@dataclass
class Book:
    title: str
    author: Author
    genre: Genre
    total_pages: int
    sessions: List[ReadingSession] = field(default_factory=list)
    is_completed: bool = False


# LIST TO STORE BOOK OBJECTS
books: List[Book] = []

# FIRST FOR LOOP: TAKE USER INPUT
n = int(input("Enter number of books: "))

for i in range(n):

    print("\n----- BOOK", i + 1, "DETAILS -----")

    title = input("Enter book title: ")
    author_name = input("Enter author name: ")
    genre_name = input("Enter genre: ")

    total_pages = int(input("Enter total book pages: "))
    pages_read = int(input("Enter pages read today: "))
    minutes = int(input("Enter reading time in minutes: "))

    status = input("Is the book completed? (yes/no): ")

    author = Author(author_name)
    genre = Genre(genre_name)

    session = ReadingSession(
        date.today(),
        pages_read,
        minutes
    )

    book = Book(
        title,
        author,
        genre,
        total_pages,
        [session],
        status.lower() == "yes"
    )

    books.append(book)


# SECOND FOR LOOP: ACCESS LIST AND ANALYSE
total_pages = 0
total_minutes = 0
completed_books = 0

print("\n========== READWISE REPORT ==========")

for book in books:

    print("\nBook Name:", book.title)
    print("Author:", book.author.name)
    print("Genre:", book.genre.name)
    print("Total Book Pages:", book.total_pages)

    book_pages = 0

    for session in book.sessions:
        book_pages += session.pages_read
        total_minutes += session.reading_minutes

    print("Pages Read:", book_pages)

    if book.is_completed:
        print("Status: Completed")
        completed_books += 1
    else:
        print("Status: In Progress")

    total_pages += book_pages


print("\n========== READING ANALYTICS ==========")

print("Total Books:", len(books))
print("Total Pages Read:", total_pages)
print("Total Reading Time:", total_minutes, "minutes")
print("Completed Books:", completed_books)
print("Books In Progress:", len(books) - completed_books)
