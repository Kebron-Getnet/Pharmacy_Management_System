
import customtkinter as ctk
from database import connect_db
from datetime import date


def create_dashboard_page(parent):

    # ==================================
    # 1. DASHBOARD COLORS
    # ==================================

    DARK_GREEN = "#04574F"
    LIGHT_GREEN = "#159D8C"
    WHITE = "#FFFFFF"
    BACKGROUND = "#F3F4F6"
    DARK_TEXT = "#222222"
    GRAY = "#777777"
    LIGHT="#A0F5A7"

    # ==================================
    # 2. DASHBOARD MAIN FRAME
    # ==================================

    page = ctk.CTkFrame(
        parent,
        fg_color=BACKGROUND,
        corner_radius=0
    )

    page.pack(
        fill="both",
        expand=True,
        padx=30,
        pady=25
    )

    # Configure columns
    page.grid_columnconfigure(
        (0, 1, 2),
        weight=1,
        uniform="card"
    )

    # Configure rows
    page.grid_rowconfigure(1, weight=1)
    page.grid_rowconfigure(2, weight=1)

    # ==================================
    # 3. DASHBOARD TITLE
    # ==================================

    title = ctk.CTkLabel(
        page,
        text="Pharmacy Dashboard",
        font=("Segoe UI", 27, "bold"),
        text_color=DARK_GREEN
    )

    title.grid(
        row=0,
        column=0,
        columnspan=3,
        sticky="w",
        pady=(5, 25)
    )

    # ==================================
    # 4. DATABASE CONNECTION
    # ==================================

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

    # ==================================
    # 5. DASHBOARD CARD INFORMATION
    # ==================================

    cards = [
        ("Total Medicines", medicine_count),
        ("Total Stock", total_stock),
        ("Sales Revenue", f"{revenue:.2f} ETB"),
        ("Total Suppliers", supplier_count),
        ("Low Stock Medicines", low_stock),
        ("Expired Medicines", expired)
    ]

    # ==================================
    # 6. CREATE DASHBOARD CARDS
    # ==================================

    for index, (name, value) in enumerate(cards):

        row = (index // 3) + 1
        col = index % 3

        card = ctk.CTkFrame(
            page,
            fg_color=DARK_GREEN,
            corner_radius=12,
            border_width=1,
            border_color="#E0E5E4"
        )

        card.grid(
            row=row,
            column=col,
            padx=5,
            pady=5,
            sticky="nsew"
        )

        # Card title
        card_title = ctk.CTkLabel(
            card,
            text=name,
            font=("Segoe UI", 23, "bold"),
            corner_radius=12,
            text_color=WHITE
        )

        card_title.pack(
            pady=(25, 10)
        )

        # Card value
        card_value = ctk.CTkLabel(
            card,
            text=str(value),
            font=("Segoe UI", 25, "bold"),
            text_color=GRAY
        )

        card_value.pack(
            pady=(5, 20)
        )

    # ==================================
    # 7. BOTTOM INFORMATION
    # ==================================

    information = ctk.CTkLabel(
        page,
        text="Statistics are calculated from your pharmacy database.",
        font=("Segoe UI", 18),
        text_color=GRAY
    )

    information.grid(
        row=3,
        column=0,
        columnspan=3,
        pady=20
    )

    return page
