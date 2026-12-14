
import customtkinter as ctk
from database import connect_db
from datetime import date


def create_dashboard_page(parent):

    page = ctk.CTkFrame(parent, fg_color="transparent")
    page.grid(row=0, column=0, sticky="nsew", padx=20, pady=15)

    page.grid_columnconfigure((0, 1, 2), weight=1)

    title = ctk.CTkLabel(
        page,
        text="Pharmacy Dashboard",
        font=("Arial", 28, "bold")
    )
    title.grid(row=0, column=0, columnspan=3,
               sticky="w", pady=20)

    # Get actual statistics
    connection = connect_db()
    cursor = connection.cursor()

    cursor.execute("SELECT COUNT(*) FROM medicines")
    medicine_count = cursor.fetchone()[0]

    cursor.execute("""
        SELECT COALESCE(SUM(quantity), 0)
        FROM medicines
    """)
    total_stock = cursor.fetchone()[0]

    cursor.execute("""
        SELECT COALESCE(SUM(total_price), 0)
        FROM sales
    """)
    revenue = cursor.fetchone()[0]

    cursor.execute("SELECT COUNT(*) FROM suppliers")
    supplier_count = cursor.fetchone()[0]

    cursor.execute("""
        SELECT COUNT(*)
        FROM medicines
        WHERE quantity <= 10
    """)
    low_stock = cursor.fetchone()[0]

    cursor.execute("""
        SELECT COUNT(*)
        FROM medicines
        WHERE expiry_date < ?
    """, (date.today().isoformat(),))
    expired = cursor.fetchone()[0]

    connection.close()

    # Dashboard cards
    cards = [
        ("Total Medicines", medicine_count),
        ("Total Stock", total_stock),
        ("Sales Revenue", f"{revenue:.2f} ETB"),
        ("Total Suppliers", supplier_count),
        ("Low Stock Medicines", low_stock),
        ("Expired Medicines", expired)
    ]

    for index, (name, value) in enumerate(cards):

        row = (index // 3) + 1
        col = index % 3

        card = ctk.CTkFrame(
            page,
            corner_radius=12,
            height=140
        )

        card.grid(
            row=row,
            column=col,
            padx=10,
            pady=15,
            sticky="nsew"
        )

        card.grid_propagate(False)

        ctk.CTkLabel(
            card,
            text=name,
            font=("Arial", 15, "bold")
        ).pack(pady=(25, 10))

        ctk.CTkLabel(
            card,
            text=str(value),
            font=("Arial", 23, "bold")
        ).pack()

    # Refresh information
    ctk.CTkLabel(
        page,
        text="Statistics are calculated from your pharmacy database.",
        font=("Arial", 13)
    ).grid(row=3, column=0, columnspan=3, pady=20)
