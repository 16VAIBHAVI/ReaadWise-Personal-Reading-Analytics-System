
from dataclasses import dataclass, asdict
from datetime import datetime
import csv
import json
import pandas as pd
import matplotlib.pyplot as plt
import seaborn as sns

# File names
JSON_FILE = "books.json"
CSV_FILE = "books.csv"

# Lambda function
calculate_progress = lambda pages_read, total_pages: (pages_read / total_pages) * 100


# Dataclass
@dataclass
class Book:
    book_id: str
    title: str
    author: str
    genre: str
    total_pages: int
    pages_read: int
    reading_date: str
    progress: float
    status: str


# Function to accept valid numbers
def get_number(message, minimum=0):
    while True:
        try:
            number = int(input(message))

            if number < minimum:
                print(f"Enter a number greater than or equal to {minimum}.")
            else:
                return number

        except ValueError:
            print("Invalid input! Enter a number.")


# Function to validate date
def get_date():
    while True:
        reading_date = input("Enter Date (DD-MM-YYYY): ").strip()

        try:
            datetime.strptime(reading_date, "%d-%m-%Y")
            return reading_date

        except ValueError:
            print("Invalid date format!")


# Function to calculate reading status
def get_status(pages_read, total_pages):
    if pages_read == total_pages:
        return "Completed"
    elif pages_read > 0:
        return "Reading"
    else:
        return "Not Started"


# Function to save book records in JSON
def save_json(books):
    try:
        book_data = [asdict(book) for book in books]

        with open(JSON_FILE, "w") as file:
            json.dump(book_data, file, indent=4)

        print("Book records saved in JSON successfully!")

    except OSError as error:
        print("Error saving JSON file:", error)


# Function to load book records from JSON
def load_json():
    try:
        with open(JSON_FILE, "r") as file:
            book_data = json.load(file)

        books = []

        for record in book_data:
            book = Book(**record)
            books.append(book)

        print("Book records loaded successfully!")
        return books

    except FileNotFoundError:
        print("No existing JSON file found. Starting new records.")
        return []

    except (json.JSONDecodeError, TypeError, KeyError) as error:
        print("Error reading JSON file:", error)
        return []


# Function to add book
def add_book(books):
    print("\n--- ADD BOOK DETAILS ---")

    book_id = input("Enter Book ID: ").strip()

    if not book_id:
        print("Book ID cannot be empty.")
        return

    for book in books:
        if book.book_id == book_id:
            print("Book ID already exists!")
            return

    title = input("Enter Book Title: ").strip()

    if not title:
        print("Book title cannot be empty.")
        return

    author = input("Enter Author Name: ").strip()

    if not author:
        print("Author name cannot be empty.")
        return

    genre = input("Enter Book Genre: ").strip()

    if not genre:
        print("Genre cannot be empty.")
        return

    total_pages = get_number("Enter Total Pages: ", 1)

    while True:
        pages_read = get_number("Enter Pages Read: ")

        if pages_read <= total_pages:
            break

        print("Pages read cannot exceed total pages.")

    reading_date = get_date()

    progress = calculate_progress(pages_read, total_pages)
    status = get_status(pages_read, total_pages)

    book = Book(
        book_id,
        title,
        author,
        genre,
        total_pages,
        pages_read,
        reading_date,
        progress,
        status
    )

    books.append(book)

    save_json(books)

    print("\nBook record added successfully!")


# Function to display one book
def display_book(book):
    print("\nBook ID:", book.book_id)
    print("Book Title:", book.title)
    print("Author:", book.author)
    print("Genre:", book.genre)
    print("Total Pages:", book.total_pages)
    print("Pages Read:", book.pages_read)
    print("Reading Date:", book.reading_date)
    print("Reading Progress:", round(book.progress, 2), "%")
    print("Reading Status:", book.status)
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
    book_id = input("\nEnter Book ID to search: ").strip()

    for book in books:
        if book.book_id == book_id:
            print("\nBook Found!")
            display_book(book)
            return

    print("Book record not found.")


# Function to update book
def update_book(books):
    book_id = input("\nEnter Book ID to update: ").strip()

    for book in books:
        if book.book_id == book_id:
            print("\nBook Found!")

            book.title = input("Enter New Book Title: ").strip() or book.title
            book.author = input("Enter New Author Name: ").strip() or book.author
            book.genre = input("Enter New Genre: ").strip() or book.genre

            book.total_pages = get_number(
                "Enter New Total Pages: ",
                max(1, book.pages_read)
            )

            while True:
                pages_read = get_number("Enter Updated Pages Read: ")

                if pages_read <= book.total_pages:
                    book.pages_read = pages_read
                    break

                print("Pages read cannot exceed total pages.")

            book.reading_date = get_date()

            book.progress = calculate_progress(
                book.pages_read,
                book.total_pages
            )

            book.status = get_status(
                book.pages_read,
                book.total_pages
            )

            save_json(books)

            print("\nBook record updated successfully!")
            return

    print("Book record not found.")


# Function to delete book
def delete_book(books):
    book_id = input("\nEnter Book ID to delete: ").strip()

    for book in books:
        if book.book_id == book_id:
            books.remove(book)

            save_json(books)

            print("Book record deleted successfully!")
            return

    print("Book record not found.")


# Function to display reading summary
def reading_summary(books):
    if not books:
        print("No book records available.")
        return

    valid_books = [
        book for book in books
        if book.progress is not None
    ]

    print("\n--- READING SUMMARY ---")
    print("Total Books:", len(books))

    if not valid_books:
        print("No reading progress records available.")
        return

    total_pages = sum(book.total_pages for book in valid_books)
    pages_read = sum(book.pages_read for book in valid_books)
    remaining_pages = total_pages - pages_read

    average_progress = sum(
        book.progress for book in valid_books
    ) / len(valid_books)

    highest_book = max(
        valid_books,
        key=lambda book: book.progress
    )

    print("Total Pages:", total_pages)
    print("Pages Read:", pages_read)
    print("Remaining Pages:", remaining_pages)
    print("Average Reading Progress:", round(average_progress, 2), "%")

    print("\nBook with Highest Reading Progress:")
    print("Title:", highest_book.title)
    print("Progress:", round(highest_book.progress, 2), "%")


# Function to display completed books
def completed_books(books):
    result = [
        book.title
        for book in books
        if book.status == "Completed"
    ]

    print("\n--- COMPLETED BOOKS ---")

    if result:
        for title in result:
            print(title)
    else:
        print("No completed books found.")


# Function to display currently reading books
def currently_reading(books):
    result = [
        book.title
        for book in books
        if book.status == "Reading"
    ]

    print("\n--- CURRENTLY READING BOOKS ---")

    if result:
        for title in result:
            print(title)
    else:
        print("No books currently being read.")


# Function to display genre summary
def genre_summary(books):
    if not books:
        print("No book records available.")
        return

    genres = {}

    for book in books:
        if book.genre in genres:
            genres[book.genre] += 1
        else:
            genres[book.genre] = 1

    print("\n--- GENRE SUMMARY ---")

    for genre, count in genres.items():
        print(genre, ":", count, "books")


# Function to export book records to CSV
def export_csv(books):
    if not books:
        print("No book records available to export.")
        return

    try:
        with open(CSV_FILE, "w", newline="") as file:

            fieldnames = [
                "Book_ID",
                "Title",
                "Author",
                "Genre",
                "Total_Pages",
                "Pages_Read",
                "Reading_Date",
                "Progress",
                "Status"
            ]

            writer = csv.DictWriter(
                file,
                fieldnames=fieldnames
            )

            writer.writeheader()

            for book in books:
                record = {
                    "Book_ID": book.book_id,
                    "Title": book.title,
                    "Author": book.author,
                    "Genre": book.genre,
                    "Total_Pages": book.total_pages,
                    "Pages_Read": book.pages_read,
                    "Reading_Date": book.reading_date,
                    "Progress": book.progress,
                    "Status": book.status
                }

                writer.writerow(record)

        print("Book dataset exported to CSV successfully!")

    except OSError as error:
        print("Error exporting CSV file:", error)


# Function to read CSV using Pandas
def view_csv_dataset():
    try:
        df = pd.read_csv(CSV_FILE)

        print("\n--- BOOK DATASET FROM CSV ---")
        print(df)

        print("\nDataset Information:")
        print("Total Records:", len(df))
        print("Total Columns:", len(df.columns))

        print("\nColumn Names:")
        print(df.columns.tolist())

    except FileNotFoundError:
        print("CSV file not found. Export the dataset first.")

    except (pd.errors.EmptyDataError, pd.errors.ParserError) as error:
        print("Error reading CSV file:", error)


# Function to identify and remove duplicate records
def remove_duplicates():
    try:
        df = pd.read_csv(CSV_FILE)

        print("\n--- DUPLICATE RECORD ANALYSIS ---")

        duplicates = df[df.duplicated(subset=["Book_ID"])]

        print("\nDuplicate Records:")
        print(duplicates)

        print("\nTotal Duplicate Records:", len(duplicates))

        cleaned_df = df.drop_duplicates(
            subset=["Book_ID"],
            keep="first"
        )

        print("\n--- CLEANED DATASET ---")
        print(cleaned_df)

        print("\nRecords after removing duplicates:", len(cleaned_df))

    except FileNotFoundError:
        print("CSV file not found. Export dataset first.")

    except (pd.errors.EmptyDataError, pd.errors.ParserError) as error:
        print("Error processing CSV file:", error)


# Function to read JSON using Pandas
def view_json_dataset():
    try:
        df = pd.read_json(JSON_FILE)

        print("\n--- BOOK DATASET FROM JSON ---")
        print(df)

        print("\nDataset Information:")
        print("Total Records:", len(df))
        print("Total Columns:", len(df.columns))

        print("\nColumn Names:")
        print(df.columns.tolist())

    except FileNotFoundError:
        print("JSON file not found.")

    except (ValueError, TypeError) as error:
        print("Error reading JSON file:", error)


# CO4 - Reading Progress Line Chart
def reading_progress_line_chart(books):
    if not books:
        print("No book records available.")
        return

    df = pd.read_json(JSON_FILE)

    df = df[["title", "progress"]]
    df = df.dropna(subset=["title", "progress"])

    if df.empty:
        print("No reading progress data available!")
        return

    df.plot(
        x="title",
        y="progress",
        kind="line",
        marker="o",
        color="green",
        linewidth=2,
        label="Reading Progress"
    )

    plt.title("Book Reading Progress")
    plt.xlabel("Book Titles")
    plt.ylabel("Reading Progress (%)")
    plt.grid(True)
    plt.legend()
    plt.tight_layout()
    plt.show()


# CO4 - Reading Progress Bar Chart
def reading_progress_bar_chart(books):
    if not books:
        print("No book records available.")
        return

    df = pd.read_json(JSON_FILE)

    df = df[["title", "progress"]]
    df = df.dropna(subset=["title", "progress"])

    if df.empty:
        print("No reading progress data available!")
        return

    ax = df.plot(
        x="title",
        y="progress",
        kind="bar",
        color="skyblue",
        edgecolor="black",
        legend=False
    )

    plt.title("Book Reading Progress")
    plt.xlabel("Book Titles")
    plt.ylabel("Reading Progress (%)")

    for bar in ax.patches:
        height = bar.get_height()

        ax.text(
            bar.get_x() + bar.get_width() / 2,
            height,
            str(round(height, 2)),
            ha="center",
            va="bottom"
        )

    plt.grid(axis="y")
    plt.tight_layout()
    plt.show()


# CO4 - Pie Chart
def pie_chart(books):
    titles = []
    progress_values = []

    for book in books:
        if book.progress is not None and book.progress > 0:
            titles.append(book.title)
            progress_values.append(book.progress)

    if len(progress_values) == 0:
        print("No reading progress data available!")
        return

    plt.figure(figsize=(7, 7))

    plt.pie(
        progress_values,
        labels=titles,
        autopct="%1.1f%%",
        startangle=90
    )

    plt.title("Book-wise Reading Progress Distribution")
    plt.show()


# CO4 - Histogram
def reading_progress_histogram(books):
    progress_values = []

    for book in books:
        if book.progress is not None:
            progress_values.append(book.progress)

    if len(progress_values) == 0:
        print("No reading progress data available!")
        return

    plt.figure(figsize=(8, 5))

    plt.hist(
        progress_values,
        bins=5,
        edgecolor="black"
    )

    plt.title("Reading Progress Distribution")
    plt.xlabel("Reading Progress (%)")
    plt.ylabel("Number of Books")

    plt.grid(axis="y")
    plt.show()


# CO4 - Scatter Plot
def reading_progress_scatter_plot(books):
    total_pages = []
    pages_read = []

    for book in books:
        if book.total_pages is not None and book.pages_read is not None:
            total_pages.append(book.total_pages)
            pages_read.append(book.pages_read)

    if len(total_pages) == 0:
        print("No reading data available!")
        return

    plt.figure(figsize=(8, 5))

    plt.scatter(total_pages, pages_read)

    plt.title("Total Pages vs Pages Read")
    plt.xlabel("Total Pages")
    plt.ylabel("Pages Read")

    plt.grid(True)
    plt.show()


# CO4 - Box Plot
def reading_progress_box_plot(books):
    progress_values = []

    for book in books:
        if book.progress is not None:
            progress_values.append(book.progress)

    if len(progress_values) == 0:
        print("No reading progress data available!")
        return

    plt.figure(figsize=(7, 5))

    plt.boxplot(progress_values)

    plt.title("Book Reading Progress Distribution")
    plt.ylabel("Reading Progress (%)")
    plt.xlabel("Books")

    plt.grid(axis="y")
    plt.show()


# CO4 - Seaborn Bar Plot
def reading_progress_seaborn(books):
    titles = []
    progress_values = []

    for book in books:
        if book.progress is not None:
            titles.append(book.title)
            progress_values.append(book.progress)

    if len(progress_values) == 0:
        print("No reading progress data available!")
        return

    plt.figure(figsize=(8, 5))

    sns.barplot(
        x=titles,
        y=progress_values,
        hue=titles,
        palette="viridis",
        legend=False
    )

    plt.title("Book Reading Progress - Seaborn")
    plt.xlabel("Book Titles")
    plt.ylabel("Reading Progress (%)")

    sns.despine()
    plt.tight_layout()
    plt.show()


# CO4 - Seaborn Line Chart
def reading_progress_seaborn_line_chart(books):
    if not books:
        print("No book records available.")
        return

    df = pd.read_json(JSON_FILE)

    df = df[["title", "progress"]]
    df = df.dropna(subset=["title", "progress"])

    if df.empty:
        print("No reading progress data available!")
        return

    plt.figure(figsize=(8, 5))

    sns.lineplot(
        data=df,
        x="title",
        y="progress",
        marker="o",
        color="red",
        linewidth=2,
        label="Reading Progress"
    )

    plt.title("Book Reading Progress - Seaborn")
    plt.xlabel("Book Titles")
    plt.ylabel("Reading Progress (%)")

    plt.grid(True)
    plt.legend()
    plt.tight_layout()
    plt.show()


# Student Management submenu
def book_management_menu(books):
    while True:
        print("\n--- BOOK MANAGEMENT ---")
        print("1. Add Book Details")
        print("2. View All Books")
        print("3. Search Book by ID")
        print("4. Update Book Details")
        print("5. Delete Book Record")
        print("6. Back to Main Menu")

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
            break

        else:
            print("Invalid choice! Please select 1 to 6.")


# Data Management submenu
def data_management_menu(books):
    while True:
        print("\n--- DATA MANAGEMENT ---")
        print("1. Save Book Data to JSON")
        print("2. Load Book Data from JSON")
        print("3. Export Book Data to CSV")
        print("4. View CSV Dataset using Pandas")
        print("5. View JSON Dataset using Pandas")
        print("6. Back to Main Menu")

        choice = input("\nEnter your choice: ").strip()

        if choice == "1":
            save_json(books)

        elif choice == "2":
            loaded_books = load_json()
            books.clear()
            books.extend(loaded_books)

        elif choice == "3":
            export_csv(books)

        elif choice == "4":
            view_csv_dataset()

        elif choice == "5":
            view_json_dataset()

        elif choice == "6":
            break

        else:
            print("Invalid choice! Please select 1 to 6.")


# Data Processing submenu
def data_processing_menu():
    while True:
        print("\n--- DATA PROCESSING ---")
        print("1. Identify and Analyze Duplicate Records")
        print("2. Back to Main Menu")

        choice = input("\nEnter your choice: ").strip()

        if choice == "1":
            remove_duplicates()

        elif choice == "2":
            break

        else:
            print("Invalid choice! Please select 1 or 2.")


# Data Visualization submenu - CO4
def data_visualization_menu(books):
    while True:
        print("\n--- DATA VISUALIZATION ---")

        print("1. Reading Progress - Line Chart")
        print("2. Reading Progress - Bar Chart")
        print("3. Reading Progress - Pie Chart")
        print("4. Reading Progress - Histogram")
        print("5. Reading Progress - Scatter Plot")
        print("6. Reading Progress - Box Plot")
        print("7. Reading Progress - Seaborn Bar Plot")
        print("8. Reading Progress - Seaborn Line Chart")
        print("9. Back to Main Menu")

        choice = input("\nEnter your choice: ").strip()

        if choice == "1":
            reading_progress_line_chart(books)

        elif choice == "2":
            reading_progress_bar_chart(books)

        elif choice == "3":
            pie_chart(books)

        elif choice == "4":
            reading_progress_histogram(books)

        elif choice == "5":
            reading_progress_scatter_plot(books)

        elif choice == "6":
            reading_progress_box_plot(books)

        elif choice == "7":
            reading_progress_seaborn(books)

        elif choice == "8":
            reading_progress_seaborn_line_chart(books)

        elif choice == "9":
            break

        else:
            print("Invalid choice! Please select 1 to 9.")


# Reading Summary and Reports submenu
def reading_reports_menu(books):
    while True:
        print("\n--- READING SUMMARY AND REPORTS ---")

        print("1. Display Reading Summary")
        print("2. Display Completed Books")
        print("3. Display Currently Reading Books")
        print("4. Display Genre Summary")
        print("5. Back to Main Menu")

        choice = input("\nEnter your choice: ").strip()

        if choice == "1":
            reading_summary(books)

        elif choice == "2":
            completed_books(books)

        elif choice == "3":
            currently_reading(books)

        elif choice == "4":
            genre_summary(books)

        elif choice == "5":
            break

        else:
            print("Invalid choice! Please select 1 to 5.")


# Main function
def main():

    # Load previous book records
    books = load_json()

    while True:
        print("\n" + "=" * 55)
        print("                     READWISE")
        print("         Personal Reading Analytics System")
        print("=" * 55)

        print("1. Book Management")
        print("2. Data Management")
        print("3. Data Processing")
        print("4. Data Visualization")
        print("5. Reading Summary and Reports")
        print("6. Exit")

        choice = input("\nEnter your choice: ").strip()

        if choice == "1":
            book_management_menu(books)

        elif choice == "2":
            data_management_menu(books)

        elif choice == "3":
            data_processing_menu()

        elif choice == "4":
            data_visualization_menu(books)

        elif choice == "5":
            reading_reports_menu(books)

        elif choice == "6":
            print("\nThank you for using ReadWise!")
            break

        else:
            print("Invalid choice! Please select 1 to 6.")


# Program execution
if __name__ == "__main__":
    main()
