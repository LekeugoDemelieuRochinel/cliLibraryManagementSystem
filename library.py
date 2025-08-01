# Requirements and Features
# 1 - add and remove books to the library
# 2- Register/remove a member
# 3- List available and borrowed books
# 4 -track which menber have borrowed which book

# from abc import ABC, abstractmethod

# Add and remove a books to the library


class Book:
    
  def __init__(self, title, author, isbn):
        self.title = title
        self.author = author
        self.isbn = isbn
        self.is_borrowed = False
    
  def display_info(self):
      if self.is_borrowed:
          status = "Borrowed" if self.is_borrowed else 'Available'
          print(f"{self.title} by {self.author} (ISBN:{self.isbn})  {status} ")
        
class Member:
    def __init__(self, name, member_id,):
        self.name = name
        self.muember_id = member_id
        self.borrowed_books = []
        
    def borrow_book(self, book):
        if not book.is_borrowed:
            self.borrowed_books.append(book)
            book.is_borrowed = True
            
            print(f"{self.name}, borrowed '{book.title}'.")
        else:
            print(f"'{book.title}' is already borrowed.")
            
    def return_book(self, book):
         if book in self.borrowed_books:
            self.borrowed_books.remove(book)
            book.is_borrowed = False
            print(f"{self.name} returned '{book.title}'.")
         else:
            print(f"{self.name} doesn't have '{book.title}'.")
        
    def display_info(self): 
        print(f"menber info: Name {self.name} (Id: {self.muember_id}) ")
        if self.borrowed_books:
         print("Borrowed books:")
        for book in self.borrowed_books:
                print(f"here is the Title of the book {book.title}")
        else:
          print(" No borrowed books.")
        
class Library:
    def __init__(self):
        # let first of all wirte a logic that will add a book
        self.books = []
        self.members = []
        
    def add_book(self, book):
        self.books.append(book)
        print(f"Add book: {book.title}")
        
    def remove_book(self, book):
        if book in self.books and not book.is_borrowed:
            self.books.remove(book)
            print(f"Remove book: {book.title}")
        else:
            print(f"Cannot remove the {book.title} It may be borrowed or not in the library")
            
    def register_member(slef, member):
        slef.members.append(member)
        print(f"Register member: {member.name}")
        
    def borrow_book(self, member, book):
        if book in self.books and member in self.members:
            member.return_book(book)
        else:
            print("Book or member not found.")
            
    def list_books(slef):
        print("\n Library Books:")
        for book in slef.books:
            book.display_info()
            
    def list_members(self):
        print("\n Library Member:")
        for member in self.members:
            member.display_info()     

if __name__ == "__main__":
    
    library = Library()
    
    book1 = Book("The 21th first century technology", "Rochinel", "tt")
    book2 = Book("Python 101", "John Doe", "654321")
    book3 = Book("first Edition","lekeugo","@43" )
    book4  = Book("django", "demelieu","@234")
    
    library.add_book(book1)
    library.add_book(book2)
    library.add_book(book3)
    library.add_book(book4)
    
    member1 = Member("Alice", 1)
    member2 = Member("Bob", 2)
    member3 = Member("Steve", 15)
    member4 = Member("Alisa", 62)
    
    library.register_member(member1)
    library.register_member(member2)
    library.register_member(member3)
    library.register_member(member4)
    
    library.borrow_book(member1, book1) 
    library.borrow_book(member2, book2)
    library.borrow_book(member3, book3)
    
     
    library.list_books()
    library.list_members()
    
    
    
    
    
    
    
        
        
        
        
        
    
        
        
    
