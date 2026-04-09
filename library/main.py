from db import add_book ,show_books , issue_book , return_book , record_update , return_book2


while True:
    print("\n1. Add Book")
    print("2. Show Books")
    print("3. Issue Book")
    print("4. Return Book")
    print("5. Exit")

    choice = int(input("Enter choice: "))

    if choice == 1:
        add_book()
    elif choice ==2:
        show_books()
    elif choice ==3:
        issue_book()
    elif choice ==4:
        return_book()
    break