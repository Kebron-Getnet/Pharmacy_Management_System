import sqlite3
from database import connect_db

# register a new medicine in the database
def add_medicine(medicine_id, name, category,
                 batch, quantity, price, expiry, supplier):

    connection = connect_db()
    cursor = connection.cursor()

    try:
        cursor.execute("""
            INSERT INTO medicines
            VALUES (?, ?, ?, ?, ?, ?, ?, ?)
        """, (
            medicine_id, name, category, batch,
            quantity, price, expiry, supplier))

        connection.commit()
        return "Medicine added successfully!"

    except sqlite3.IntegrityError:
        return "Medicine ID or batch number already exists!"

    finally:
        connection.close()

# retrieve all registered medicine records from the database
def get_medicines():

    connection = connect_db()
    cursor = connection.cursor()

    cursor.execute("SELECT * FROM medicines")

    records = cursor.fetchall()

    connection.close()

    return records

# search for medicines by ID or name using a keyword provided
  def search_medicine(keyword):

    connection = connect_db()
    cursor = connection.cursor()

    cursor.execute("""
        SELECT * FROM medicines
        WHERE medicine_id LIKE ?
        OR medicine_name LIKE ?
    """, (f"%{keyword}%", f"%{keyword}%"))

    records = cursor.fetchall()

    connection.close()

    return records

#update the details of an existing medicine record
def update_medicine(medicine_id, name, category,
                    batch, quantity, price, expiry, supplier):

    connection = connect_db()
    cursor = connection.cursor()

    try:
        cursor.execute("""
            UPDATE medicines
            SET medicine_name = ?,
                category = ?,
                batch_number = ?,
                quantity = ?,
                unit_price = ?,
                expiry_date = ?,
                supplier = ?
            WHERE medicine_id = ?
        """, (
            name, category, batch, quantity,
            price, expiry, supplier, medicine_id))

        connection.commit()

        if cursor.rowcount == 0:
            return "Medicine not found!"

        return "Medicine updated successfully!"

    except sqlite3.IntegrityError:
        return "This batch number already exists!"

    finally:
        connection.close()

# remove a medicine record from the database using its ID
def delete_medicine(medicine_id):

    connection = connect_db()
    cursor = connection.cursor()

    cursor.execute("""
        DELETE FROM medicines
        WHERE medicine_id = ?
    """, (medicine_id,))

    connection.commit()

    if cursor.rowcount == 0:
        message = "Medicine not found!"
    else:
        message = "Medicine deleted successfully!"

    connection.close()

    return message
