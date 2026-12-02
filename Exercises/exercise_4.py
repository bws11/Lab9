class Book:
    def __init__(self, title: str, author: str, is_avaliable: bool):
        self.title = title
        self.author = author
        self.is_avaliable = is_avaliable

class Library:
    def __init__(self):
        self.books: list[Book] = []

    def add_book(self, book: Book) -> None:
        self.books.append(book)

    def borrow_book(self, book: str) -> None:
        for library_book in self.books:
            if library_book.title.lower() == book.lower() and library_book.is_avaliable == True:
                library_book.is_avaliable = False

    def return_book(self, book: str) -> None:
        for library_book in self.books:
            if library_book.title.lower() == book.lower() and library_book.is_avaliable == False:
                library_book.is_avaliable = True

    def display_books(self) -> None:
        print("\nAll books in the Library right now -----------------------------------------------------------------")
        for book in self.books:
            print(f"The title is {book.title}, the author is {book.author} and it is{" not" if book.is_avaliable == False else ""} avaliable")


my_lib = Library()
book_1 = Book("The beginning", "John", True)
book_2 = Book("Wethering Heights", "Someone", False)
my_lib.add_book(book_1)
my_lib.add_book(book_2)

my_lib.display_books()

my_lib.borrow_book("the beginning")
my_lib.display_books()

my_lib.return_book("the beginning")
my_lib.display_books()