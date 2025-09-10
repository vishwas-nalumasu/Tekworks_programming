library = {}

while True:
    print("\nLibrary Operations:")
    print("1. Add Book")
    print("2. Remove Book")
    print("3. Search Book by ID")
    print("4. Update Book Title")
    print("5. Display All Books")
    print("6. Count Total Books")
    print("7. Check if Book Title Exists")
    print("8. Exit")

    choice = int(input("\nEnter choice: "))

    if choice==1:
        book_id=input("Enter the book id")
        book_title=input("enter the title")

        library[book_id]=book_title

    elif choice==2:
        x=input("Enter the book to be removed:")
        if x in library:
            library.pop(x)
        else:
            print("book not present")
    elif choice==3:
        x=input("Enter the book_id to serach")
        if x in library:
            print("wow! book_id is present")
        else:
            print("book_id not present")
    elif choice==4:
        y=input("enter the book_id")
        x=input("enter the book_title to update")
        library[y]=x
    elif choice==5:
        print(library)
    elif choice==6:
        print(len(library))
    elif choice==7:
        x=input("Enter the book_title")
        if x in book_title:
            print(x,"is present")
        else:
            print("not present")
    elif choice==8:
        exit(0)