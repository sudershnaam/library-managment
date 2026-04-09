import mysql.connector

conn = mysql.connector.connect(
    host="localhost",
    user="root",
    password="1234",
    database="library"
)

cursor = conn.cursor()

# FUNCTIONS

# added book in book tables
def add_book():
    book_name = input("Enter book name.\n").strip()
    author = input("Enter author name.\n").strip()
    quantity = int(input("Enter books quantity.\n"))
    cursor.execute("insert into books (book_name , author , quantity) values (%s , %s , %s)",(book_name , author , quantity))
    conn.commit()
    print("Book added successfully!")

# show tables data
def show_books():
    cursor.execute("select * from books")
    data = cursor.fetchall()
    print("Here is all books->")

    for row in data:
        print(f"ID: {row[0]}, Name: {row[1]}, Author: {row[2]}, Qty: {row[3]}")

# issues book 

def issue_book():
    student_id = int(input("Enter students id:\n"))
    book_id = int(input("Enter book id:\n"))

    cursor.execute("Insert into issue (student_id , book_id ,  issue_date) values (%s , %s , CURDATE())", (student_id , book_id))
    conn.commit()
    print(" Book Issued successfully")

# return book
def return_book():
    issue_id = int(input("Enter issue_id:\n"))
    cursor.execute("update issue set return_date = CURDATE() where issue_id =%s", (issue_id,))
    print("Rows affected:", cursor.rowcount)
    conn.commit()
    print("successfully returned")

# record
def record_update():
    student_id = int(input("Enter you ID:\n"))
    book_id = int(input("Enter book ID:\n"))

    cursor.execute("select quantity from books where book_id = %s" , (book_id,))
    result = cursor.fetchone()

    if result is None:
        print("Book is not available.")
        return
    
    quantity = result[0]

    if quantity > 0:

        # 👇 issue entry
        cursor.execute(
            "INSERT INTO issue (student_id, book_id, issue_date) VALUES (%s, %s, CURDATE())",
            (student_id, book_id)
        )

        # 👇 quantity -1
        cursor.execute(
            "UPDATE books SET quantity = quantity - 1 WHERE book_id = %s",
            (book_id,)
        )

        conn.commit()
        print("Book issued successfully ✅")

    else:
        print("Book not available ❌")

def return_book2():
    issue_id = int(input("Enter issue_id:\n"))
    cursor.execute("SELECT book_id FROM issue WHERE issue_id = %s", (issue_id,))
    result = cursor.fetchone()

    if result is None:
        print("ISSUE Id is invalid")
        return

    Book_id = result[0]
    cursor.execute("UPDATE issue SET return_date = CURDATE() WHERE issue_id = %s", (issue_id,))
    cursor.execute('''UPDATE books 
SET quantity = quantity + 1 
WHERE book_id = %s''', (Book_id,))
    conn.commit()
    print("book sumbitted.")