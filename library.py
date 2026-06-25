from book import Book
from student import Student


class Library:
    def __init__(self):
        self.books = []
        self.students = []

    # BOOK
    def add_book(self):
        book_id = input("Book ID: ")
        title = input("Title: ")
        author = input("Author: ")

        while True:
            try:
                quantity = int(input("Quantity: "))

                if quantity < 0:
                    raise ValueError

                break

            except ValueError:
                print("Invalid quantity!")

        book = Book(
            book_id,
            title,
            author,
            quantity
        )

        self.books.append(book)
        print("Book added successfully.")

    def view_books(self):
        if not self.books:
            print("No books found.")
            return

        for book in self.books:
            book.show_info()

    def search_book(self):
        book_id = input("Enter book ID: ")

        for book in self.books:
            if book.id == book_id:
                print("Book found:")
                book.show_info()
                return

        print("Book not found.")

    def delete_book(self):
        book_id = input("Enter book ID: ")

        for book in self.books:
            if book.id == book_id:
                self.books.remove(book)
                print("Book deleted.")
                return

        print("Book not found.")

    # STUDENT
    def add_student(self):
        student_id = input("Student ID: ")
        name = input("Name: ")
        class_name = input("Class: ")

        student = Student(
            student_id,
            name,
            class_name
        )

        self.students.append(student)

        print("Student added successfully.")

    def view_students(self):
        if not self.students:
            print("No students found.")
            return

        for student in self.students:
            student.show_info()

    def search_student(self):
        student_id = input("Enter student ID: ")

        for student in self.students:
            if student.id == student_id:
                print("Student found:")
                student.show_info()
                return

        print("Student not found.")

    def delete_student(self):
        student_id = input("Enter student ID: ")

        for student in self.students:
            if student.id == student_id:
                self.students.remove(student)
                print("Student deleted.")
                return

        print("Student not found.")

    # BORROW BOOK
    def borrow_book(self):
        student_id = input("Student ID: ")
        book_id = input("Book ID: ")

        student = None
        book = None

        for s in self.students:
            if s.id == student_id:
                student = s

        for b in self.books:
            if b.id == book_id:
                book = b

        if student is None:
            print("Student not found.")
            return

        if book is None:
            print("Book not found.")
            return

        if book.borrow_book():
            print("Borrow successful.")
        else:
            print("Book out of stock.")

    # RETURN BOOK
    def return_book(self):
        book_id = input("Book ID: ")

        for book in self.books:
            if book.id == book_id:
                book.return_book()
                print("Return successful.")
                return

        print("Book not found.")