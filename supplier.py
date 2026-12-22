from database import connect_db
import sqlite3
# register a new supplier in the database
def add_supplier(supplier_id, name, phone, email, address):

    connection = connect_db()
    cursor = connection.cursor()

    try:
        cursor.execute("""
            INSERT INTO suppliers
            VALUES (?, ?, ?, ?, ?)
        """, (supplier_id, name, phone, email, address))

        connection.commit()
        return "Supplier added successfully!"

    except sqlite3.IntegrityError:
        return "Supplier ID already exists!"

    finally:
        connection.close()

# retrieve all registered supplier records
def get_suppliers():

    connection = connect_db()
    cursor = connection.cursor()

    cursor.execute("SELECT * FROM suppliers")

    records = cursor.fetchall()
    connection.close()

    return records

#  search suppliers by ID or name
def search_supplier(keyword):

    connection = connect_db()
    cursor = connection.cursor()

    cursor.execute("""
        SELECT * FROM suppliers
        WHERE supplier_id LIKE ?
        OR supplier_name LIKE ?
    """, (f"%{keyword}%", f"%{keyword}%"))

    records = cursor.fetchall()
    connection.close()

    return records

# update existing supplier information
def update_supplier(supplier_id, name, phone, email, address):

    connection = connect_db()
    cursor = connection.cursor()

    cursor.execute("""
        UPDATE suppliers
        SET supplier_name = ?,
            phone = ?,
            email = ?,
            address = ?
        WHERE supplier_id = ?
    """, (name, phone, email, address, supplier_id))

    connection.commit()

    if cursor.rowcount == 0:
        result = "Supplier not found!"
    else:
        result = "Supplier updated successfully!"

    connection.close()
    return result

# delete a supplier record using its ID
def delete_supplier(supplier_id):

    connection = connect_db()
    cursor = connection.cursor()

    cursor.execute("""
        DELETE FROM suppliers
        WHERE supplier_id = ?
    """, (supplier_id,))

    connection.commit()

    if cursor.rowcount == 0:
        result = "Supplier not found!"
    else:
        result = "Supplier deleted successfully!"

    connection.close()
    return result
