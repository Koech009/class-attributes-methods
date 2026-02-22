class Library:
    total_books = 0  # Class variable to keep track of total books in the library

    def __init__(self, title, author, year):
        self.title = title
        self.author = author
        self.year = year
        Library.total_books += 1  # Increment total_books each time a new book is added

    @classmethod
    def get_total_books(cls):
        # Class method to return total books
        return f" Total number of books in the library: {cls.total_books}"


print(Library.get_total_books())  # Print total books before adding any books
book1 = Library("To Kill a Mockingbird", "Harper Lee",
                1960)  # Create first book instance
book2 = Library("1984", "George Orwell", 1949)  # Create second book instance
print(Library.get_total_books())  # Print total books after adding two books
book3 = Library("The Great Gatsby", "F. Scott Fitzgerald",
                1925)  # Create third book instance
print(Library.get_total_books())  # Print total books after adding three books
