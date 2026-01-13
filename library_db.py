import mysql.connector   # type: ignore
from tabulate import tabulate # type: ignore

con = mysql.connector.connect(host="localhost", user="root", 
                              password="Irene", database="library_db")
cur = con.cursor()

def add():
    title = input("Enter Book Title :")
    author =input("Enter Author Name :" )
    price = int(input("Enter Price :"))
    status ="Available"
    sql ="insert into books (title,author,price,status)values(%s,%s,%s,%s)"
    cur.execute(sql,(title,author,price,status))
    con.commit()

def issues():
    book_id = int(input("Enter Book book_id issues :")) 
    sql ="update books set status='Issued'where book_id = %s and status = 'Available'"
    cur.execute(sql,(book_id,))
    con.commit()

def return_book():
    book_id = int(input("Enter BOOK ID : "))
    sql = "update books set status='Available'where book_id=%s and status='Issued'"
    cur.execute(sql,(book_id,))
    con.commit()

def available_books():
    cur.execute("select * from books where status='Available'")
    data = cur.fetchall()
    print(tabulate(data,headers=["book_id","Title","Author","Price","Status"]))

def issued_books():
    cur.execute("select * from books where status='Issued'")
    data = cur.fetchall()
    print(tabulate(data,headers=["book_id","Title","Author","Price","Status"]))



while True:
    print("""
    1.Add Book
    2.Issue Book
    3.Return Book
    4.View Available Books
    5.View Issued Books
    6.EXIT      

    """)

    choice = int(input("ENTER CHOICE: "))

    if choice == 1:
        add()
    elif choice == 2:
        issues()
    elif choice == 3:
        return_book()
    elif choice == 4:
        available_books()
    elif choice == 5:
        issued_books()
    elif choice == 6:
        break        

