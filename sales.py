
import sqlite3
from datetime import datetime
from database import connect_db


def make_sale(medicine_id, quantity_sold):

    connection = connect_db()
    cursor = connection.cursor()

    try:
        # Find the medicine
        cursor.execute("""
            SELECT medicine_name, quantity, unit_price
            FROM medicines
            WHERE medicine_id = ?
        """, (medicine_id,))

        medicine = cursor.fetchone()

        if medicine is None:
            return "Medicine not found!"

        name, stock, price = medicine

        # Validate quantity
        if quantity_sold <= 0:
            return "Quantity must be greater than zero!"

        if quantity_sold > stock:
            return "Insufficient stock!"

        # Calculate total price
        total = quantity_sold * price

        # Reduce medicine stock
        cursor.execute("""
            UPDATE medicines
            SET quantity = quantity - ?
            WHERE medicine_id = ?
        """, (quantity_sold, medicine_id))

        # Record the sale
        cursor.execute("""
            INSERT INTO sales (
                medicine_id,
                medicine_name,
                quantity_sold,
                unit_price,
                total_price,
                sale_date
            )
            VALUES (?, ?, ?, ?, ?, ?)
        """, (
            medicine_id,
            name,
            quantity_sold,
            price,
            total,
            datetime.now().strftime("%Y-%m-%d %H:%M:%S")
        ))

        connection.commit()

        return f"Sale successful! Total: {total:.2f} ETB"

    except sqlite3.Error as error:
        connection.rollback()
        return f"Database error: {error}"

    finally:
        connection.close()


def get_sales():

    connection = connect_db()
    cursor = connection.cursor()

    cursor.execute("SELECT * FROM sales ORDER BY sale_id DESC")

    records = cursor.fetchall()

    connection.close()

    return records
