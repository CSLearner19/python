class Book:
    def __init__(self,title,author):
        self.title = title
        self.author = author
        self.is_borrowed = False
    def borrow(self):
        if not self.is_borrowed: 
            self.is_borrowed = True
            print(f"'{self.title}' by {self.author} has been borrowed.")
        else:
            print(f"'{self.title}' is already borrowed.")
    def return_book(self):
        if self.is_borrowed:
            self.is_borrowed = False
            print(f"'{self.title}' by {self.author} has been returned.")
        else:
            print(f"'{self.title}' was not burrowed.")
book1=Book("Harry Potter","JK Rowling")
book2=Book("The Hobbit","JRR Tolkien")
book3=Book("1984","George Orwell")
book1.borrow()
book2.borrow()
book1.return_book()
book3.borrow()
book2.return_book()
book3.return_book()