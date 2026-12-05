#Create a repeatable class to hold details of individual books
class Book:
    #The initialisation function
    def __init__(self, title, author, available = True):
        self.title = title
        self.author = author
        self.available = available
#Create library class to hold books in an array
class Library:
    #The initialisation function
    def __init__(self):
        self.books = []
    #The function for adding a book
    def add_book(self, book):
        self.books.append(book)
    #Search function for book title that makes use of lambdas
    def search_by_title(self, title):
        search_title = lambda book: book.title.lower() == title.lower()
        return list(filter(search_title, self.books))
    #Search function for author that makes use of lambdas
    def search_by_author(self, author):
            search_author = lambda book: book.author.lower() == author.lower()
            return list(filter(search_author, self.books))
    #Function to update book availability using lambdas
    def update_availability(self, title, available):
        update_book = lambda book: setattr(book, 'available', available) if book.title.lower() == title.lower() else None
        list(map(update_book, self.books))

#Create instances of book classes:
book1 = Book("The Fellowship of the Ring", "JRR Tolkien")
book2 = Book("The Two Towers", "JRR Tolkien")
book3 = Book("The Return of the King", "JRR Tolkien")

#Create library class
library = Library()

#Add the books to the library
library.add_book(book1)
library.add_book(book2)
library.add_book(book3)

#Search for a book by title
print("Search result for 'The Fellowship of the Ring':")
for book in library.search_by_title("The Fellowship of the Ring"):
     print(f"- {book.title} by {book.author}")

#Search for books by author
print("Books by author 'JRR Tolkien':")
for book in library.search_by_author("JRR Tolkien"):
     print(f"- {book.title} by {book.author}")

#Update book availability for a book
library.update_availability("The Return of the King", False)

#Check the updated availability
print("Availability of 'The Return of the King':")
for book in library.search_by_title("The Return of the King"):
     print(f"- {book.title} is {'available' if book.available else 'not available'}")
