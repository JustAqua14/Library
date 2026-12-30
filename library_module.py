import sqlite3

class Library():
    
    def __init__(self,conn):
        self.conn = conn
    
    def checkout(self,catalog,title):
        """ Marks a book as checked out"""
        with self.conn:
            cursor = self.conn.execute(
                    "UPDATE books SET Availability = 0 WHERE Catalog_id = ? AND lower(Title) = lower(?) AND Availability = 1",
                    (catalog, title)
                )
        if cursor.rowcount == 0:
            print("No matching book available.")
        else:
            print(f"\nChecked out:{title}")
            print("")
        self.summary()

    def return_book(self,catalog,title):
        """ Marks a book as available again"""
        with self.conn:
            cursor = self.conn.execute(
                    "UPDATE books SET Availability = 1 WHERE Catalog_id = ? AND lower(Title) = lower(?) AND Availability = 0",
                    (catalog, title)
                )
        if cursor.rowcount == 0:
            print("No matching checked out book.")
        else:
            print(f"\nChecked in:{title}")
            print("")
        self.summary()

    def add_book(self,catalog,title,details=None):
        """Adds a new book entry"""
        details = {k.title(): v for k, v in (details or {}).items()}
        author = details.pop("Author", None)
        extra = ", ".join(f"{k}={v}" for k, v in details.items()) if details else None

        try:
            with self.conn:
                self.conn.execute(
                        "INSERT INTO books (Catalog_id,Title, Author, Details) VALUES(?,?,?,?)",
                        (catalog, title, author, extra),
                    )
        except sqlite3.IntegrityError:
            print("That catalog number already exists.")
            return
        self.summary()

    def edit_book(self,catalog,column,new_value):
        
        column = column.strip().title()
        if column not in ("Title","Author","Details"):
            print("You can only edit Title, Author, or Details.")
            return
        if column == "Title" and not new_value.strip():
            print("You can't leave the title blank.")
            return
        row = self.conn.execute(
            "SELECT 1 FROM books WHERE Catalog_id = ?", (catalog,)
            ).fetchone()

        if row is None:
            print("That catalog number is not in the library.")
            return

        with self.conn:
            self.conn.execute(
                f"UPDATE books SET {column} = ? WHERE Catalog_id = ?",(new_value,catalog),
              )
        self.summary()

    def summary(self):
        """Lists the current books in the library"""
        with self.conn:
            cursor = self.conn.execute(
                    "SELECT * FROM books ORDER BY Catalog_id",
                )
            rows = cursor.fetchall()
            
            if not rows:
                print("\nThe library is empty.")
            for row in rows:
                print(f"Catalog id: {row[0]}\nTitle: {row[1]}\nAuthor: {row[2]}\nDetails: {row[3]}\nAvailability: {row[4]}")
                print("")
