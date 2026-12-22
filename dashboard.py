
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
    BACKGROUND = "#F3F6F5"
    DARK_TEXT = "#263238"
    GRAY = "#77817F"
    BORDER = "#E3EAE8"

    # ==================================
    # 2. DASHBOARD MAIN FRAME
    # ==================================

    page = ctk.CTkScrollableFrame(
        parent,
        fg_color=BACKGROUND,
        corner_radius=0,
        scrollbar_button_color=LIGHT_GREEN,
        scrollbar_button_hover_color=DARK_GREEN
    )

    page.pack(
        fill="both",
        expand=True,
        padx=25,
        pady=20
    )

    # Configure columns
    page.grid_columnconfigure(
        (0, 1, 2),
        weight=1,
        uniform="cards"
    )

    # Configure rows
    page.grid_rowconfigure((1, 2), weight=1)

    # ==================================
    # 3. DASHBOARD HEADER
    # ==================================

    header = ctk.CTkFrame(
        page,
        fg_color="transparent"
    )

    header.grid(
        row=0,
        column=0,
        columnspan=3,
        sticky="ew",
        pady=(0, 22)
    )

    title = ctk.CTkLabel(
        header,
        text="Welcome to PharmaCare",
        font=("Segoe UI", 27, "bold"),
        text_color=DARK_GREEN
    )

    title.pack(anchor="w")

    subtitle = ctk.CTkLabel(
        header,
        text="Here's an overview of our pharmacy today.",
        font=("Segoe UI", 13),
        text_color=GRAY
    )

    subtitle.pack(
        anchor="w",
        pady=(3, 0)
    )

    # ==================================
    # 4. DATABASE STATISTICS
    # ==================================

    connection = None

    try:

        connection = connect_db()
        cursor = connection.cursor()

        # Total medicines
        cursor.execute(
            "SELECT COUNT(*) FROM medicines"
        )

        medicine_count = cursor.fetchone()[0] or 0

        # Total stock
        cursor.execute("""
            SELECT COALESCE(SUM(quantity), 0)
            FROM medicines
        """)

        total_stock = cursor.fetchone()[0] or 0

        # Sales revenue
        cursor.execute("""
            SELECT COALESCE(SUM(total_price), 0)
            FROM sales
        """)

        revenue = cursor.fetchone()[0] or 0

        # Total suppliers
        cursor.execute(
            "SELECT COUNT(*) FROM suppliers"
        )

        supplier_count = cursor.fetchone()[0] or 0

        # Low stock medicines
        cursor.execute("""
            SELECT COUNT(*)
            FROM medicines
            WHERE quantity <= 10
        """)

        low_stock = cursor.fetchone()[0] or 0

        # Expired medicines
        cursor.execute("""
            SELECT COUNT(*)
            FROM medicines
            WHERE expiry_date < ?
        """, (date.today().isoformat(),))

        expired = cursor.fetchone()[0] or 0

    finally:

        if connection:
            connection.close()

    # ==================================
    # 5. DASHBOARD CARD INFORMATION
    # ==================================

    cards = [

        (
            "💊",
            "Total Medicines",
            str(medicine_count),
            "Medicines registered"
        ),

        (
            "📦",
            "Total Stock",
            str(total_stock),
            "Units currently available"
        ),

        (
            "💰",
            "Sales Revenue",
            f"{revenue:,.2f} ETB",
            "Total recorded revenue"
        ),

        (
            "🚚",
            "Total Suppliers",
            str(supplier_count),
            "Registered suppliers"
        ),

        (
            "⚠️",
            "Low Stock Medicines",
            str(low_stock),
            "Medicines needing restocking"
        ),

        (
            "⏰",
            "Expired Medicines",
            str(expired),
            "Medicines past expiry date"
        )

    ]

    # ==================================
    # 6. CREATE DASHBOARD CARDS
    # ==================================

    for index, (emoji, name, value, description) in enumerate(cards):

        row = (index // 3) + 1
        column = index % 3

        card = ctk.CTkFrame(
            page,
            fg_color=WHITE,
            corner_radius=14,
            border_width=1,
            border_color=BORDER
        )

        card.grid(
            row=row,
            column=column,
            sticky="nsew",
            padx=8,
            pady=8
        )

        # Green accent strip
        accent = ctk.CTkFrame(
            card,
            width=6,
            fg_color=LIGHT_GREEN,
            corner_radius=5
        )

        accent.pack(
            side="left",
            fill="y",
            padx=(0, 12),
            pady=12
        )

        # Card content
        card_content = ctk.CTkFrame(
            card,
            fg_color="transparent"
        )

        card_content.pack(
            side="left",
            fill="both",
            expand=True,
            padx=(5, 8),
            pady=15
        )

        # Icon and title
        heading = ctk.CTkFrame(
            card_content,
            fg_color="transparent"
        )

        heading.pack(fill="x")

        icon_label = ctk.CTkLabel(
            heading,
            text=emoji,
            font=("Segoe UI Emoji", 22)
        )

        icon_label.pack(
            side="left",
            padx=(0, 8)
        )

        name_label = ctk.CTkLabel(
            heading,
            text=name,
            font=("Segoe UI", 14, "bold"),
            text_color=GRAY
        )

        name_label.pack(side="left")

        # Main value
        value_label = ctk.CTkLabel(
            card_content,
            text=value,
            font=("Segoe UI", 25, "bold"),
            text_color=DARK_GREEN
        )

        value_label.pack(
            anchor="w",
            pady=(12, 2)
        )

        # Description
        description_label = ctk.CTkLabel(
            card_content,
            text=description,
            font=("Segoe UI", 11),
            text_color=GRAY
        )

        description_label.pack(anchor="w")

    # ==================================
    # 7. BOTTOM INFORMATION
    # ==================================

    information = ctk.CTkFrame(
        page,
        fg_color=DARK_GREEN,
        corner_radius=12
    )

    information.grid(
        row=3,
        column=0,
        columnspan=3,
        sticky="ew",
        padx=8,
        pady=(20, 5)
    )

    info_label = ctk.CTkLabel(
        information,
        text="Your pharmacy statistics are connected to your database.",
        font=("Segoe UI", 13, "bold"),
        text_color=WHITE
    )

    info_label.pack(
        padx=18,
        pady=15
    )

    return page
