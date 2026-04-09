# library-managment

# 📚 Library Management System (Python + MySQL)

## 🔹 Project Description

This project is a **Library Management System** developed using **Python and MySQL**. It is designed to manage the core operations of a library, such as adding books, issuing books to students, returning books, and maintaining records efficiently.

The system follows a **database-driven approach**, where all data is stored in a MySQL database, and Python is used to interact with the database through queries and logic.

---

## 🔹 Key Features

* 📥 **Add Books**
  Users can add new books to the library with details like book name, author, and quantity.

* 📤 **View Books**
  Displays all available books along with their details and current stock.

* 📚 **Issue Book**
  Allows issuing a book to a student only if it is available in stock.
  Automatically reduces the quantity of the book.

* 🔄 **Return Book**
  Updates the return date and increases the quantity of the book when returned.

* 🔗 **Database Integration**
  Uses relational database concepts like **primary keys** and **foreign keys** to maintain data integrity.

---

## 🔹 Technologies Used

* **Python** (Core Logic & Backend)
* **MySQL** (Database Management)
* **mysql-connector-python** (Database Connectivity)

---

## 🔹 Database Structure

The system uses three main tables:

1. **Books Table** – Stores book details and quantity
2. **Students Table** – Stores student information
3. **Issue Table** – Tracks which student issued which book and return status

---

## 🔹 How It Works

1. Books are added to the database with available quantity.
2. Students can issue books if stock is available.
3. Each issue is recorded in the issue table with the issue date.
4. When a book is returned, the return date is updated and stock is increased.

---

## 🔹 Learning Outcomes

This project demonstrates:

* CRUD operations (Create, Read, Update)
* Database design and relationships
* Python-MySQL integration
* Real-world problem solving
* Debugging and logical thinking

---

## 🔹 Conclusion

The Library Management System is a beginner-to-intermediate level project that provides hands-on experience in building a real-world application using Python and SQL. It can be further enhanced with a graphical user interface, authentication system, or data analytics features.

---
