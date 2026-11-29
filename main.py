"""Smart Library Management System - Unit 2."""
from pathlib import Path
import json

DATA_FILE = Path(__file__).with_name("library.json")

def default_library():
    return [
        {"book_id":"B1001","title":"The Great Gatsby","author":"F. Scott Fitzgerald","publisher":"Scribner","category":"Fiction","available":True,"price":10.99,"shelf_number":"A-14","isbn":("978","0743273565"),"publication":(1925,"1st Edition","Scribner")},
        {"book_id":"B1002","title":"Dune","author":"Frank Herbert","publisher":"Ace","category":"Sci-Fi","available":True,"price":14.50,"shelf_number":"B-02","isbn":("978","0441172719"),"publication":(1965,"1st Edition","Ace")},
        {"book_id":"B1003","title":"1984","author":"George Orwell","publisher":"Secker & Warburg","category":"Fiction","available":False,"price":9.99,"shelf_number":"A-08","isbn":("978","0451524935"),"publication":(1949,"1st Edition","Secker & Warburg")}
    ]

def save_library(library):
    DATA_FILE.write_text(json.dumps(library, indent=2), encoding="utf-8")

def load_library():
    if not DATA_FILE.exists():
        lib=default_library(); save_library(lib); return lib
    try:
        lib=json.loads(DATA_FILE.read_text(encoding="utf-8"))
        for b in lib:
            b["isbn"]=tuple(b.get("isbn",("978","0000000000")))
            b["publication"]=tuple(b.get("publication",(0,"Unknown","Unknown")))
        return lib
    except (OSError,json.JSONDecodeError):
        return default_library()

def normalize_title(title):
    return " ".join(title.strip().split()).title()

def validate_isbn(isbn):
    d=isbn.replace("-","").strip()
    return d.isdigit() and len(d)==13

def isbn_to_tuple(isbn):
    d=isbn.replace("-","").strip()
    return (d[:3],d[3:])

def find_by_id(library, book_id):
    for b in library:
        if b["book_id"].lower()==book_id.strip().lower(): return b
    return None

def find_by_title(library, title):
    t=normalize_title(title).lower()
    for b in library:
        if b["title"].lower()==t: return b
    return None

def add_book(library, book_id, title, author, publisher, category, isbn, price, shelf_number):
    book_id=book_id.strip().upper()
    if find_by_id(library,book_id): return False,"Book already exists. Book ID must be unique."
    if not validate_isbn(isbn): return False,"Invalid ISBN. Enter exactly 13 digits (hyphens allowed)."
    try:
        price=float(price)
        if price<0: raise ValueError
    except ValueError: return False,"Price must be a non-negative number."
    library.append({"book_id":book_id,"title":normalize_title(title),"author":" ".join(author.strip().split()),
                    "publisher":" ".join(publisher.strip().split()),"category":" ".join(category.strip().split()).title(),
                    "available":True,"price":price,"shelf_number":shelf_number.strip().upper(),
                    "isbn":isbn_to_tuple(isbn),"publication":(0,"Unknown",publisher.strip())})
    return True,"Book added successfully."

def update_book(library, book_id, field, new_value):
    b=find_by_id(library,book_id)
    allowed={"title","author","publisher","category","price","shelf_number"}
    if not b: return False,"Book Not Found"
    field=field.strip().lower()
    if field not in allowed: return False,"Allowed fields: "+", ".join(sorted(allowed))
    if field=="price":
        try:
            new_value=float(new_value)
            if new_value<0: raise ValueError
        except ValueError: return False,"Price must be a non-negative number."
    elif field=="title": new_value=normalize_title(new_value)
    else: new_value=" ".join(str(new_value).strip().split())
    b[field]=new_value
    return True,"Book updated successfully."

def remove_book(library, book_id):
    b=find_by_id(library,book_id)
    if not b: return False,"Book Not Found"
    library.remove(b); return True,"Book removed successfully."

def search_books(library, keyword):
    k=keyword.strip().lower()
    return [b for b in library if k in b["title"].lower()]

def find_by_author(library, author):
    a=author.strip().lower()
    return [b for b in library if b["author"].lower()==a]

def available_books(library): return [b for b in library if b["available"]]
def unique_categories(library): return {b["category"] for b in library}
def unique_authors(library): return {b["author"] for b in library}
def count_available(library): return sum(1 for b in library if b["available"])
def sort_books(library): return sorted(library,key=lambda b:b["title"].lower())

def borrow_book(library, book_id):
    b=find_by_id(library,book_id)
    if not b: return False,"Book Not Found"
    if not b["available"]: return False,"Book is already borrowed."
    b["available"]=False; return True,"Book borrowed successfully."

def return_book(library, book_id):
    b=find_by_id(library,book_id)
    if not b: return False,"Book Not Found"
    if b["available"]: return False,"Book is already available."
    b["available"]=True; return True,"Book returned successfully."

def display_book(b):
    print(f"\n{b['book_id']} | {b['title']}")
    print(f"Author: {b['author']} | Publisher: {b['publisher']}")
    print(f"Category: {b['category']} | Price: ₹{b['price']:.2f}")
    print(f"ISBN: {'-'.join(b['isbn'])} | Shelf: {b['shelf_number']}")
    print(f"Publication: {' | '.join(map(str,b['publication']))} | Available: {'Yes' if b['available'] else 'No'}")

def display_books(books):
    if not books: print("No books found."); return
    for b in books: display_book(b)

def report(library):
    print("\n===== LIBRARY REPORT =====")
    print("Total books:",len(library))
    print("Available books:",count_available(library))
    print("Borrowed books:",len(library)-count_available(library))
    print("Unique categories:",", ".join(sorted(unique_categories(library))) or "None")
    print("Unique authors:",", ".join(sorted(unique_authors(library))) or "None")

def demonstrate_structures(library):
    if not library: print("Add a book first."); return
    b=library[0]
    print("\n===== DATA STRUCTURE DEMONSTRATION =====")
    print(f"String: {b['title']} -> first character = {b['title'][0]}")
    print(f"List: {len(library)} book dictionaries")
    print(f"Tuple: ISBN = {b['isbn']}")
    print(f"Set: {unique_categories(library)}")
    print(f"Dictionary keys: {list(b.keys())}")

def menu():
    library=load_library()
    while True:
        print("""\n========== SMART LIBRARY MANAGEMENT SYSTEM ==========
1. Add new book
2. Display all books
3. Search book by title
4. Search books by keyword
5. Find books by author
6. Update book details
7. Remove book
8. Borrow book
9. Return book
10. Display available books
11. Show unique categories/authors
12. Sort books by title
13. Library report
14. Demonstrate five data structures
0. Exit
======================================================""")
        c=input("Enter your choice: ").strip()
        if c=="1":
            args=[input("Book ID: "),input("Title: "),input("Author: "),input("Publisher: "),input("Category: "),input("ISBN (13 digits): "),input("Price: ₹"),input("Shelf number: ")]
            ok,msg=add_book(library,*args); print(msg)
            if ok: save_library(library)
        elif c=="2": display_books(library)
        elif c=="3":
            b=find_by_title(library,input("Enter exact title: "))
            display_book(b) if b else print("Book Not Found")
        elif c=="4": display_books(search_books(library,input("Enter title keyword: ")))
        elif c=="5": display_books(find_by_author(library,input("Enter author name: ")))
        elif c=="6":
            ok,msg=update_book(library,input("Book ID: "),input("Field (title/author/publisher/category/price/shelf_number): "),input("New value: ")); print(msg)
            if ok: save_library(library)
        elif c=="7":
            ok,msg=remove_book(library,input("Book ID: ")); print(msg)
            if ok: save_library(library)
        elif c=="8":
            ok,msg=borrow_book(library,input("Book ID: ")); print(msg)
            if ok: save_library(library)
        elif c=="9":
            ok,msg=return_book(library,input("Book ID: ")); print(msg)
            if ok: save_library(library)
        elif c=="10": display_books(available_books(library))
        elif c=="11":
            print("Unique categories:",sorted(unique_categories(library)))
            print("Unique authors:",sorted(unique_authors(library)))
        elif c=="12": display_books(sort_books(library))
        elif c=="13": report(library)
        elif c=="14": demonstrate_structures(library)
        elif c=="0": print("Thank you for using the Smart Library Management System."); break
        else: print("Invalid choice.")

if __name__=="__main__": menu()
