# Creating a dictionary
Books = [
    {"title": "The Great Gatsby", "author": "F. Scott Fitzgerald", "year": 1925, "genre": "Fiction", "read": True},
    {"title": "1984", "author": "George Orwell", "year": 1949, "genre": "Dystopian", "read": False},
    {"title": "To Kill a Mockingbird", "author": "Harper Lee", "year": 1960, "genre": "Fiction", "read": True},
    {"title": "Moby Dick", "author": "Herman Melville", "year": 1851, "genre": "Adventure", "read": False},
    {"title": "Pride and Prejudice", "author": "Jane Austen", "year": 1813, "genre": "Romance", "read": True},
    {"title": "The Catcher in the Rye", "author": "J.D. Salinger", "year": 1951, "genre": "Fiction", "read": False},
    {"title": "Brave New World", "author": "Aldous Huxley", "year": 1932, "genre": "Dystopian", "read": True},
    {"title": "The Hobbit", "author": "J.R.R. Tolkien", "year": 1937, "genre": "Fantasy", "read": True},
    {"title": "Fahrenheit 451", "author": "Ray Bradbury", "year": 1953, "genre": "Dystopian", "read": False},
    {"title": "Crime and Punishment", "author": "Fyodor Dostoevsky", "year": 1866, "genre": "Psychological Fiction", "read": True}
]


def add_book():
    bookDetails=input("Enter Book details..")
   
    Books["title"]=input("Enter book title: "),
    Books["author"]=input("Enter author: "),
    Books["year"]=int(input("Enter publication year: ")),
    Books["genre"]=input("Enter genre: "),
    Books["read"]= input("Have you read this book? (yes/no): ").strip().lower() == "yes"
    
    print(f"{Books} added sucessfully sucessfully")

def remove_book():
    book_title=input("Enter title of the book to delete")
    print(book_title)
    for b in Books:

        if book_title==Books["title"]:
            Books.remove(b)
            print(f"{Books} removed sucessfully")

    print("Removing a book...")

def search_book():
    print("Searching for a book...")

def Display_book():
    print("Searching for a book...")

def Display_statistics():
    #total books, percentage read
    print("Searching for a book...")

def Exit():
    print("Invalid choice!")

# Dictionary mapping choices to functions
menu_options = {
    1: add_book,
    2: remove_book,
    3: search_book
}

choice = int(input("Enter your choice: "))
menu_options.get(choice, Exit)()  # Calls the function based on choice

