import sqlite3
from create_table import create_table
from library_module import Library
    
print("\tLibrary dictionary system")

conn = sqlite3.connect("library.db")
create_table(conn.cursor())
conn.commit()
      
library = Library(conn)
library.summary()

print("\n\tWhat would you like to do with the library?\n")

while True:
    action = input("\tC for checkout, R to return a book, E to edit or A to add book('done' to quit)").strip().lower()

    if action == "c":
        count = conn.execute("Select COUNT(*) FROM books WHERE Availability = 1").fetchone()[0]
        if count == 0:
            print("No books available to checkout.")
            continue
   
        num = input("Enter the catalog number:").strip()
        name = input("Enter the title:").strip()
        library.checkout(num,name)


    elif action == "r":      
        num = input("Enter the catalog number:").strip()
        name = input("Enter the title:").strip()
        library.return_book(num,name)

    
    elif action == "a":
        detail_dict={}
        num = input("Enter the catalog number:").strip()
        name = input("Enter the new title:").strip()
        
        while not num or not name:
            print('Empty or invalid input. Try again.')
            num = input("Enter the catalog number:").strip()
            name = input("Enter the new title:").strip()

        while True:
           try:
               int(num)
               break
           except ValueError:
               num = input("Catalog number has to be a number. Try again: ")
               
        
        while True:
            detail = input('Enter additional info(e.g. Author=someone), or "done" to end:')
            if detail.lower().strip() == "done":
                break
            if "=" not in detail:
                print("Please use key=value format.")
                continue
            key, value = detail.split("=",1)
            detail_dict[key.strip()]=value.strip()
            
        library.add_book(num, name, detail_dict)
    
    elif action == "e":
        catalog = input("Enter the catalog id that needs to be edited: ")
        column = input("Enter the column that needs to be edited: ")
        new_value = input("Enter the new value: ")
        library.edit_book(catalog,column,new_value)

        
    elif action.lower()=="done":
        conn.close()
        break
    
    else:
        print("Invalid input!")
