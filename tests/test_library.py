import sys
from pathlib import Path
import unittest
sys.path.insert(0, str(Path(__file__).resolve().parents[1]))
from main import *

def sample():
    return [
      {"book_id":"B1","title":"Dune","author":"Frank Herbert","publisher":"Ace","category":"Sci-Fi","available":True,"price":10.0,"shelf_number":"A1","isbn":("978","0441172719"),"publication":(1965,"1st","Ace")},
      {"book_id":"B2","title":"1984","author":"George Orwell","publisher":"Penguin","category":"Fiction","available":False,"price":8.0,"shelf_number":"A2","isbn":("978","0451524935"),"publication":(1949,"1st","Penguin")},
      {"book_id":"B3","title":"Emma","author":"Jane Austen","publisher":"Penguin","category":"Fiction","available":True,"price":7.0,"shelf_number":"A3","isbn":("978","0141439580"),"publication":(1815,"1st","Penguin")}
    ]

class TestLibrary(unittest.TestCase):
    def test_strings(self):
        self.assertEqual(normalize_title("  the great gatsby  "), "The Great Gatsby")
        self.assertTrue(validate_isbn("978-0-13-468599-1"))
        self.assertFalse(validate_isbn("123"))

    def test_search(self):
        lib=sample()
        self.assertEqual(find_by_title(lib,"dune")["book_id"],"B1")
        self.assertEqual(len(search_books(lib,"9")),1)
        self.assertIsNone(find_by_title(lib,"Missing"))

    def test_tuple_set(self):
        lib=sample()
        self.assertIsInstance(lib[0]["isbn"],tuple)
        self.assertEqual(unique_categories(lib),{"Sci-Fi","Fiction"})

    def test_dictionary(self):
        lib=sample()
        ok,_=add_book(lib,"B4","Python Basics","Test","Pub","Programming","9781234567890","12","B1")
        self.assertTrue(ok)
        ok,_=update_book(lib,"B4","title","advanced python")
        self.assertTrue(ok)
        self.assertEqual(find_by_id(lib,"B4")["title"],"Advanced Python")
        ok,_=remove_book(lib,"B4")
        self.assertTrue(ok)
        self.assertIsNone(find_by_id(lib,"B4"))

    def test_borrow_return(self):
        lib=sample()
        self.assertEqual(count_available(lib),2)
        ok,_=borrow_book(lib,"B1")
        self.assertTrue(ok)
        self.assertEqual(count_available(lib),1)
        ok,_=return_book(lib,"B1")
        self.assertTrue(ok)
        self.assertEqual(count_available(lib),2)

    def test_duplicate(self):
        lib=sample()
        ok,msg=add_book(lib,"B1","X","A","P","F","9781234567890",1,"X")
        self.assertFalse(ok)
        self.assertIn("already exists",msg)

if __name__=="__main__":
    unittest.main()
