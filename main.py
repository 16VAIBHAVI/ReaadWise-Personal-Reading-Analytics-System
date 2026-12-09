
from dataclasses import dataclass, asdict
from datetime import datetime


# Lambda function
calculate_average = lambda total, count: total / count


# Dataclass
@dataclass
class Book:
    title: str
    author: str
    genre: str
    total_pages: int
    pages_read: int
    minutes: int
    completed: str


# Function to accept valid numbers
def get_number(message):

    while True:
        try:
            number = int(input(message))

            if number < 0:
                print("Value cannot be negative.")
            else:
                return number

        except ValueError:
            print("Invalid input! Enter a number.")


# Function to add book
def add_book(books):

    print("\n--- ADD BOOK DETAILS ---")

    title = input("Enter book name: ").strip()

    if not title:
        print("Book name cannot be empty.")
        return

    author = input("Enter author name: ").strip()

    if not author:
        print("Author name cannot be empty.")
        return

    genre = input("Enter genre: ").strip()

    if not genre:
        print("Genre cannot be empty.")
        return

    total = get_number("Enter total book pages: ")
    pages = get_number("Enter pages read: ")

    if pages > total:
        print("Pages read cannot exceed total pages.")
        return

    minutes = get_number("Enter reading time in minutes: ")

    while True:
        status = input("Is the book completed? (yes/no): ").lower()

        if status == "yes" or status == "no":
            break

        print("Enter yes or no.")

    book = Book(
        title,
        author,
        genre,
        total,
        pages,
        minutes,
        status
    )

    books.append(book)

    print("\nBook added successfully!")


# Function to display one book
def display_book(book):

    print("\nBook Name:", book.title)
    print("Author:", book.author)
    print("Genre:", book.genre)
    print("Total Pages:", book.total_pages)
    print("Pages Read:", book.pages_read)
    print("Reading Time:", book.minutes, "minutes")

    if book.completed == "yes":
        print("Status: Completed")
    else:
        print("Status: In Progress")

    print("-" * 50)


# Function to view all books
def view_books(books):

    print("\n--- ALL BOOK RECORDS ---")

    if not books:
        print("No book records available.")
        return

    for book in books:
        display_book(book)


# Function to search book
def search_book(books):

    title = input("\nEnter book name to search: ").strip()

    for book in books:

        if book.title.lower() == title.lower():
            print("\nBook Found!")
            display_book(book)
            return

    print("Book not found.")


# Function to update book
def update_book(books):

    title = input("\nEnter book name to update: ").strip()

    for book in books:

        if book.title.lower() == title.lower():

            print("\nBook Found!")

            book.author = input("Enter new author name: ")
            book.genre = input("Enter new genre: ")

            book.total_pages = get_number("Enter total pages: ")

            while True:
                pages = get_number("Enter pages read: ")

                if pages <= book.total_pages:
                    book.pages_read = pages
                    break

                print("Pages read cannot exceed total pages.")

            book.minutes = get_number("Enter reading time: ")

            while True:
                status = input("Is the book completed? (yes/no): ").lower()

                if status == "yes" or status == "no":
                    book.completed = status
                    break

                print("Enter yes or no.")

            print("\nBook updated successfully!")
            return

    print("Book not found.")


# Function to delete book
def delete_book(books):

    title = input("\nEnter book name to delete: ").strip()

    for book in books:

        if book.title.lower() == title.lower():

            books.remove(book)

            print("Book deleted successfully!")
            return

    print("Book not found.")


# Function to display reading analytics
def reading_analytics(books):

    if not books:
        print("No book records available.")
        return

    total_books = len(books)

    total_pages = sum(book.pages_read for book in books)

    total_minutes = sum(book.minutes for book in books)

    completed_books = sum(
        1 for book in books if book.completed == "yes"
    )

    average_pages = calculate_average(
        total_pages,
        total_books
    )

    print("\n--- READING ANALYTICS ---")

    print("Total Books:", total_books)
    print("Total Pages Read:", total_pages)
    print("Total Reading Time:", total_minutes, "minutes")
    print("Completed Books:", completed_books)
    print("Books In Progress:", total_books - completed_books)
    print("Average Pages Per Book:", round(average_pages, 2))


# Function to display completed books
def completed_books(books):

    result = [
        book.title
        for book in books
        if book.completed == "yes"
    ]

    print("\n--- COMPLETED BOOKS ---")

    if result:
        for title in result:
            print(title)
    else:
        print("No completed books found.")


# Main function
def main():

    books = []

    while True:

        print("\n" + "=" * 55)
        print("                 READWISE")
        print("        Personal Reading Analytics System")
        print("=" * 55)

        print("1. Add Book Details")
        print("2. View All Books")
        print("3. Search Book")
        print("4. Update Book Details")
        print("5. Delete Book Record")
        print("6. Display Reading Analytics")
        print("7. Display Completed Books")
        print("8. Exit")

        choice = input("\nEnter your choice: ").strip()

        if choice == "1":
            add_book(books)

        elif choice == "2":
            view_books(books)

        elif choice == "3":
            search_book(books)

        elif choice == "4":
            update_book(books)

        elif choice == "5":
            delete_book(books)

        elif choice == "6":
            reading_analytics(books)

        elif choice == "7":
            completed_books(books)

        elif choice == "8":
            print("\nThank you for using ReadWise!")
            break

        else:
            print("Invalid choice! Please select 1 to 8.")


# Program execution
if __name__ == "__main__":
    main()
