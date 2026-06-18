print("AK Library")
allbooks = []
borrowedbooks = []
while True:
    print("""1. Get list of all books
2. List of borrowed books
3. Exit""")
    
    a = int(input("What do you choose: "))
    if a == 1:
        print(allbooks)
        print("""1. Add new book
2. Remove a book""")
        
        b = int(input("What do you want to do: "))
        if b == 1:
            newbook = input("Title of new book: ")
            allbooks.append(newbook)
            if newbook in allbooks:
                print("This book is already in there.")
        if b == 2:
            removebook = input("Title of book to remove: ")
            allbooks.remove(removebook)
            print(allbooks)
    
    if a == 2:
        print(borrowedbooks)
        print("""1. Borrow a book
2. Return a book""")
        c = int(input("What do you want to do: "))
        if c == 1:
            borrow = input("Title of the book: ")
            borrowedbooks.append(borrow)
        if c == 2:
            return = input("Title of the book: ")
            borrowedbooks.remove(return)
            
    if a == 3:
        break
