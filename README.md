Library Management System (Python & MySQL)

Project Overview

The **Library Management System** is a console-based application developed using **Python**
and **MySQL** to manage basic library operations.

It enables efficient handling of book records, including adding new books, issuing books,
returning books, and viewing available or issued books with persistent database storage.

This project demonstrates practical implementation of **database connectivity**, **CRUD
 operations**, and **menu-driven application design**.

## Objectives

* To automate basic library book management tasks

* To practice Python–MySQL integration

* To implement real-time database operations using SQL

* To build a structured, maintainable console application

---

## Features

* Add new books to the library database

* Issue books only if they are available

* Return previously issued books

* Display available books in a formatted table

* Display issued books in a formatted table

* Data persistence using MySQL

---

## Technologies Used

* **Programming Language:** Python

* **Database:** MySQL

* **Libraries:**

  * `mysql-connector-python`

  * `tabulate`

---

## System Requirements

* Python 3.x

* MySQL Server

* MySQL Connector for Python

---

## Database Design

**Database Name:** `library_db`

**Table Name:** `books`

```sql
CREATE TABLE books (
    book_id INT AUTO_INCREMENT PRIMARY KEY,
    title VARCHAR(100) NOT NULL,
    author VARCHAR(100) NOT NULL,
    price INT NOT NULL,
    status VARCHAR(20) NOT NULL
);
```

---

## Application Workflow

1. The application establishes a connection to the MySQL database.

2. A menu-driven interface is displayed.

3. Based on user selection, the system performs:

   * Insert operations for adding books

   * Update operations for issuing and returning books

   * Select queries for viewing book records

4. Results are displayed in a tabular format using the `tabulate` library.

---

## Installation & Execution

### Step 1: Install Required Libraries

```bash
pip install mysql-connector-python tabulate
```

### Step 2: Configure Database

* Create the database and table in MySQL.

* Update database credentials in the Python file:

```python
host="localhost"
user="root"
password="your_password"
database="library_db"
```

### Step 3: Run the Application

```bash
python library.py
```

---

## Key Learning Outcomes

* Python and MySQL database connectivity

* SQL queries for insert, update, and select operations

* Menu-driven program logic

* Data validation using conditions

* Structured coding practices

---

## Limitations

* No user authentication system

* Console-based interface only

* No search or reporting features

---

## Future Enhancements

* Role-based user login (Admin / User)

* Book search functionality

* Due date and fine management

* Graphical User Interface (GUI)

* Export reports to files

---

## Author

**Mariya Roseline**

B.Sc. Computer Science

