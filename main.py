library = {
    'books': [],
    'members': []
}
def main():
    while True:
        print('1) working with books.')
        print('2) working with member.')
        print('3) REPORTS.')
        print('4) EXIT')
        choice = get_input('Choose what u want to do: ', 1, 4)
        if choice == 1:
            menu_books()
        elif choice == 2:
            menu_membership()
        elif choice == 3:
            menu_reports()
        elif choice == 4:
            break

def get_input(prompt, start, end):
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
        choice = get_input('Choose what u want to do: ', 1, 4)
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
        print('6) Back')
        choice = get_input('Choose what u want to do: ', 1, 6)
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
            break
def menu_reports():
    pass

def add_book():
    name = input('Type the name of the book: ')
    writer = input('Type the name of the writer: ')
    book = {
        'name': name,
        'writer': writer
    }
    library['books'].append(book)
def delete_book():
    books = library['books']
    index = get_input('Type the index of the book: ', 0, len(books))
    book = books.pop(index)
    print(f'The {book['name']} book is deleted.')

    # print(f'The {library['books'].pop(get_input('Type the index of the book: ', 0, len(library['books'])))['name']} book is deleted.')

def show_book():
    books = library['books']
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
    members = library['members']
    name = input('Type the name: ')
    last_name = input('Type the last name: ')
    member = {
        'name': name,
        'last_name':last_name
    }
    members.append(member)

def delete_member():
    members = library['members']
    index = get_input('Type the index: ', 0, len(members))
    member = members.pop(index)
    print(f'this {member['name']} is deleted.')

def show_member():
    members = library['members']
    if members:
        for member in members:
            if member == members[-1]:
                print(member)
            else:    
                print(member, end= ',\n')
    else:
        print('it\'s none')       

def borrow_book():
     pass

def buy_book():
    pass
if __name__ == '__main__':
    main()