def create_table(cursor):
    cursor.execute("""
            CREATE TABLE IF NOT EXISTS books (
            Catalog_id INTEGER PRIMARY KEY,
            Title TEXT NOT NULL,
            Author TEXT,
            Details TEXT,
            Availability INTEGER NOT NULL DEFAULT 1
            )
    """)