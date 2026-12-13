class Library:
    def __init__(self,):
        self.books: list[Book] = []
        self.members: list[Member] = []

    def add_book(self, book: Book):
        self.books.append(book)
    
    def create_book(self, name: str, writer: str):
        book = Book(name, writer)
        self.add_book(book)

class Member:
    def __init__(self, full_name):
        self.full_name = full_name
        self.borrow = []
        self.buy = []

    def __str__(self):
        return self.full_name

class Book:
    def __init__(self, name, writer):
        self.name = name
        self.writer = writer

    def __str__(self):
        return f'{self.name} by {self.writer}'

library = Library()

def main():
    while True:
        print('1) working with books.')
        print('2) working with member.')
        print('3) REPORTS.')
        print('4) EXIT')
        choice = get_number('Choose what u want to do: ', 1, 4)
        if choice == 1:
            menu_books()
        elif choice == 2:
            menu_membership()
        elif choice == 3:
            menu_reports()
        elif choice == 4:
            break

def get_number(prompt, start, end):
    while True:
        choice = input(prompt)
        check = choice.isdigit()
        if check:
            choice = int(choice)
            if choice >= start and choice <= end:
                return choice
            else:
                print(f'it is not between {start} and {end}.')
        else:
            print('U should give an int.')

def menu_books():
    while True:
        print('1) add book')
        print('2) delete book')
        print('3) show book')
        print('4) Back')
        choice = get_number('Choose what u want to do: ', 1, 4)
        if choice == 1:
            add_book()
        elif choice == 2:
            delete_book()
        elif choice == 3:
            show_book()
        elif choice == 4:
            break 

def menu_membership():
    while True:
        print('1) add member')
        print('2) delete member')
        print('3) show')
        print('4) borrow book')
        print('5) buy book')
        print('6) return book')
        print('7) Back')
        choice = get_number('Choose what u want to do: ', 1, 7)
        if choice == 1:
            add_member()
        elif choice == 2:
            delete_member()
        elif choice == 3:
            show_member()
        elif choice == 4:
            borrow_book()
        elif choice == 5:
            buy_book()
        elif choice == 6:
            return_book()
        elif choice == 7:
            break   

def menu_reports():
    while True:
        print('1) reports borrow')
        print('2) reports buy')
        print('3) Back')
        choice = get_number('Choose what u want to do: ', 1, 3)
        if choice == 1:
            reports_borrow()
        elif choice == 2:
            reports_buy()
        elif choice == 3:
            break

def add_book():
    name = get_input('Type the name of the book: ')
    writer = get_input('Type the name of the writer: ')
    library.create_book(name, writer)
    print(f'The {name} book is added.')

def delete_book():
    books = library.books
    index = get_number('Type the index of the book: ', 0, len(books))
    book = books.pop(index)
    print(f'The {book.name} book is deleted.')

    # print(f'The {library['books'].pop(get_number('Type the index of the book: ', 0, len(library['books'])))['name']} book is deleted.')

def show_book():
    books = library.books
    if books:
        for book in books:
            if book == books[-1]:
                print(book)
            else:    
                print(book, end = ',\n')
    else:
        print('There are not any books.')

def get_book(name):
    books = library['books']
    for book in books:
        if book['name'] == name:
            return book

def add_member():
    members = library.members
    full_name: str = get_input('Type the full name: ')
    member = Member(full_name)
    members.append(member)
    print(f'{member.full_name} has been added')

def delete_member():
    members = library.members
    index = get_number('Type the index: ', 0, len(members))
    member = members.pop(index)
    print(f'this {member.full_name} is deleted.')

def show_member():
    members = library.members
    if members:
        for member in members:
            if member == members[-1]:
                print(member)
            else:    
                print(member, end= ',\n')
    else:
        print('it\'s none')      

def borrow_book():
    members = library.members
    books = library.books
    index_member = get_number('Type the member index: ', 0, len(members))
    member = members[index_member]
    index_book = get_number('Type the book index: ', 0, len(books))
    book = books.pop(index_book)
    member.borrow.append(book)
    print(f'{member.full_name} has borrowed: {book.name}')

def buy_book():
    members = library.members
    books = library.books
    index_member = get_number('Type the member index: ', 0, len(members))
    member = members[index_member]
    index_book = get_number('Type the book index: ', 0, len(books))
    book = books.pop(index_book)
    member.buy.append(book)
    print(f'{member.full_name} has bought: {book.name}')
    
def return_book():
    members = library.members
    index_member = get_number('Type the member index: ', 0, len(members))
    member = members[index_member]
    borrow = member.borrow
    index_book = get_number('Type the book index: ', 0, len(borrow))
    book = borrow.pop(index_book)
    library.books.append(book)
    print(f'{member.full_name} have returned: {book.name}')

def get_input(prompt):
    while True:
        choice = input(prompt)
        if choice != '':
            return choice

def reports_borrow():
    members = library.members
    for member in members:
        book_name = []
        if member.borrow != []:
            for book in member.borrow:
                book_name.append(book.name)
            if member == members[-1]:
                print(f'{member.full_name} has borrowed {book_name} books')
            else:   
                print(f'{member.full_name} has borrowed {book_name} books', end=',\n')
        else:
            print(f'{member.full_name} didn\'t borrow book')

def reports_buy():
    members = library.members
    for member in members:
        book_name= []
        if member.borrow != []:
            for book in member.borrow:
                book_name.append(book.name)
            if member.buy != []:
                if member == members[-1]:
                    print(f'{member.full_name} has bought {member.buy} books')
                else:   
                    print(f'{member.full_name} has bought {member.buy} books', end=',\n')
        else:
            print(f'{member.full_name} didn\'t buy book')

if __name__ == '__main__':
    main()