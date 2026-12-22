import sqlite3
#making a connection to the pharmacy SQLite database
def connect_db():
    connection = sqlite3.connect("pharmacy.db")
    return connection
#creating the medicine table to store medicine inventory info
def create_table():
    connection = connect_db()
    cursor = connection.cursor()
    cursor.execute("""
        CREATE TABLE IF NOT EXISTS medicines (
            medicine_id TEXT PRIMARY KEY,
            medicine_name TEXT NOT NULL,
            category TEXT NOT NULL,
            batch_number TEXT NOT NULL UNIQUE,
            quantity INTEGER NOT NULL,
            unit_price REAL NOT NULL,
            expiry_date TEXT NOT NULL,
            supplier TEXT NOT NULL   )
    """)
    #creating sales table to record medicine transactions
    cursor.execute("""
        CREATE TABLE IF NOT EXISTS sales (
            sale_id INTEGER PRIMARY KEY AUTOINCREMENT,
            medicine_id TEXT NOT NULL,
            medicine_name TEXT NOT NULL,
            quantity_sold INTEGER NOT NULL,
            unit_price REAL NOT NULL,
            total_price REAL NOT NULL,
            sale_date TEXT NOT NULL   )
    """)
    #creating suppliers table to store suppliers contact info
    cursor.execute("""
        CREATE TABLE IF NOT EXISTS suppliers (
            supplier_id TEXT PRIMARY KEY,
            supplier_name TEXT NOT NULL,
            phone TEXT NOT NULL,
            email TEXT,
            address TEXT NOT NULL )
    """)
    connection.commit()
    connection.close()
    print("Medicines table created successfully!")
#executing the database table creation function when the file runs
if __name__ == "__main__":
    create_table()
