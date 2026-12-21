



import customtkinter as ctk
from database import connect_db
from datetime import date

def create_dashboard_page(parent):

    # Allow the dashboard to expand inside its parent
    parent.grid_columnconfigure(0, weight=1)
    parent.grid_rowconfigure(0, weight=1)

    # Dashboard main frame
    page = ctk.CTkFrame(
        parent,
        fg_color="#90EE90",
        corner_radius=15
    )

    page.grid(
        row=0,
        column=0,
        sticky="nsew"
    )

    # Configure dashboard columns
    page.grid_columnconfigure(
        (0, 1, 2),
        weight=1,
        uniform="card"
    )

    # Configure dashboard rows
    page.grid_rowconfigure(1, weight=1)
    page.grid_rowconfigure(2, weight=1)

    # Dashboard title
    title = ctk.CTkLabel(
        page,
        text="Pharmacy Dashboard",
        font=("Arial", 28, "bold"),
        text_color="#003D36"
    )

    title.grid(
        row=0,
        column=0,
        columnspan=3,
        pady=20
    )

    # Connect to database
    connection = connect_db()
    cursor = connection.cursor()

    # Total medicines
    cursor.execute("SELECT COUNT(*) FROM medicines")
    medicine_count = cursor.fetchone()[0]

    # Total stock
    cursor.execute("""
        SELECT COALESCE(SUM(quantity), 0)
        FROM medicines
    """)
    total_stock = cursor.fetchone()[0]

    # Total sales revenue
    cursor.execute("""
        SELECT COALESCE(SUM(total_price), 0)
        FROM sales
    """)
    revenue = cursor.fetchone()[0]

    # Total suppliers
    cursor.execute("SELECT COUNT(*) FROM suppliers")
    supplier_count = cursor.fetchone()[0]

    # Low-stock medicines
    cursor.execute("""
        SELECT COUNT(*)
        FROM medicines
        WHERE quantity <= 10
    """)
    low_stock = cursor.fetchone()[0]

    # Expired medicines
    cursor.execute("""
        SELECT COUNT(*)
        FROM medicines
        WHERE expiry_date < ?
    """, (date.today().isoformat(),))

    expired = cursor.fetchone()[0]

    connection.close()

    # Dashboard card information
    cards = [
        ("Total Medicines", medicine_count),
        ("Total Stock", total_stock),
        ("Sales Revenue", f"{revenue:.2f} ETB"),
        ("Total Suppliers", supplier_count),
        ("Low Stock Medicines", low_stock),
        ("Expired Medicines", expired)
    ]

    # Create dashboard cards
    for index, (name, value) in enumerate(cards):

        row = (index // 3) + 1
        col = index % 3

        card = ctk.CTkFrame(
            page,
            corner_radius=45,
            height=100,
            fg_color="#003D36",
            border_width=1,
            border_color="#159D8C"
        )

        card.grid(
            row=row,
            column=col,
            padx=30,
            pady=25,
            sticky="nsew"
        )

        card.grid_propagate(False)

        # Card title
        ctk.CTkLabel(
            card,
            text=name,
            font=("Segoe UI", 25, "bold"),
            text_color="#FFFFFF"
        ).pack(pady=(25, 10))

        # Card value
        ctk.CTkLabel(
            card,
            text=str(value),
            font=("Segoe UI", 22, "bold"),
            text_color="#90EE90"
        ).pack(pady=20, padx=7)

    # Bottom information
    ctk.CTkLabel(
        page,
        text="Statistics are calculated from your pharmacy database.",
        font=("Arial", 13),
        text_color="#003D36"
    ).grid(
        row=3,
        column=0,
        columnspan=3,
        pady=20
    )
