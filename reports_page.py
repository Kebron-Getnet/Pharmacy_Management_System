
import customtkinter as ctk
from tkinter import ttk

from database import connect_db
from sales import get_sales
from datetime import date, timedelta


def create_reports_page(parent):

    # ==================================
    # 1. SCROLLABLE MAIN PAGE
    # ==================================

    page = ctk.CTkScrollableFrame(
        parent,
        fg_color="transparent",
        corner_radius=0
    )

    page.grid(
        row=0,
        column=0,
        sticky="nsew",
        padx=15,
        pady=10
    )

    page.grid_columnconfigure(0, weight=1)

    # ==================================
    # 2. PAGE HEADER
    # ==================================

    header = ctk.CTkFrame(
        page,
        fg_color="transparent"
    )

    header.grid(
        row=0,
        column=0,
        sticky="ew",
        pady=10
    )

    header.grid_columnconfigure(0, weight=1)

    title = ctk.CTkLabel(
        header,
        text="Pharmacy Reports",
        font=("Arial", 26, "bold"),
        text_color="#04574F"
    )

    title.grid(
        row=0,
        column=0,
        sticky="w"
    )

    # ==================================
    # 3. STATISTICS FRAME
    # ==================================

    stats = ctk.CTkFrame(
        page,
        fg_color="#FFFFFF",
        corner_radius=12
    )

    stats.grid(
        row=1,
        column=0,
        sticky="ew",
        pady=10
    )

    for col in range(4):
        stats.grid_columnconfigure(col, weight=1)

    medicine_label = ctk.CTkLabel(
        stats,
        text="Total Medicines\n0",
        font=("Arial", 18, "bold"),
        text_color="#04574F"
    )

    medicine_label.grid(
        row=0, column=0,
        padx=15, pady=20
    )

    stock_label = ctk.CTkLabel(
        stats,
        text="Total Stock\n0",
        font=("Arial", 18, "bold"),
        text_color="#04574F"
    )

    stock_label.grid(
        row=0, column=1,
        padx=15, pady=20
    )

    sales_label = ctk.CTkLabel(
        stats,
        text="Total Revenue\n0.00 ETB",
        font=("Arial", 18, "bold"),
        text_color="#04574F"
    )

    sales_label.grid(
        row=0, column=2,
        padx=15, pady=20
    )

    supplier_label = ctk.CTkLabel(
        stats,
        text="Total Suppliers\n0",
        font=("Arial", 18, "bold"),
        text_color="#04574F"
    )

    supplier_label.grid(
        row=0, column=3,
        padx=15, pady=20
    )

    # ==================================
    # 4. LOW STOCK SECTION
    # ==================================

    low_title = ctk.CTkLabel(
        page,
        text="Low Stock Medicines (10 or fewer)",
        font=("Arial", 18, "bold"),
        text_color="#04574F"
    )

    low_title.grid(
        row=2,
        column=0,
        sticky="w",
        pady=10
    )

    table_frame = ctk.CTkFrame(page)

    table_frame.grid(
        row=3,
        column=0,
        sticky="ew",
        pady=5
    )

    table_frame.grid_columnconfigure(0, weight=1)

    table_frame.grid_rowconfigure(0, weight=1)

    columns = (
        "Medicine ID",
        "Medicine Name",
        "Quantity"
    )

    table = ttk.Treeview(
        table_frame,
        columns=columns,
        show="headings",
        height=5
    )

    for column in columns:

        table.heading(column, text=column)

        table.column(
            column,
            width=180,
            anchor="center"
        )

    table.grid(
        row=0,
        column=0,
        sticky="nsew"
    )

    low_scrollbar = ttk.Scrollbar(
        table_frame,
        orient="vertical",
        command=table.yview
    )

    low_scrollbar.grid(
        row=0,
        column=1,
        sticky="ns"
    )

    table.configure(
        yscrollcommand=low_scrollbar.set
    )

    # ==================================
    # 5. EXPIRY ALERT SECTION
    # ==================================

    expiry_title = ctk.CTkLabel(
        page,
        text="Medicine Expiry Alerts",
        font=("Arial", 18, "bold"),
        text_color="#04574F"
    )

    expiry_title.grid(
        row=4,
        column=0,
        sticky="w",
        pady=10
    )

    expiry_frame = ctk.CTkFrame(page)

    expiry_frame.grid(
        row=5,
        column=0,
        sticky="ew",
        pady=5
    )

    expiry_frame.grid_columnconfigure(0, weight=1)

    expiry_columns = (
        "Medicine ID",
        "Medicine Name",
        "Expiry Date",
        "Quantity",
        "Status"
    )

    expiry_table = ttk.Treeview(
        expiry_frame,
        columns=expiry_columns,
        show="headings",
        height=5
    )

    for column in expiry_columns:

        expiry_table.heading(
            column,
            text=column
        )

        expiry_table.column(
            column,
            width=140,
            anchor="center"
        )

    expiry_table.grid(
        row=0,
        column=0,
        sticky="ew"
    )

    expiry_scrollbar = ttk.Scrollbar(
        expiry_frame,
        orient="vertical",
        command=expiry_table.yview
    )

    expiry_scrollbar.grid(
        row=0,
        column=1,
        sticky="ns"
    )

    expiry_table.configure(
        yscrollcommand=expiry_scrollbar.set
    )

    # ==================================
    # 6. SALES HISTORY SECTION
    # ==================================

    history_title = ctk.CTkLabel(
        page,
        text="Recent Sales History",
        font=("Arial", 18, "bold"),
        text_color="#04574F"
    )

    history_title.grid(
        row=6,
        column=0,
        sticky="w",
        pady=10
    )

    history_frame = ctk.CTkFrame(page)

    history_frame.grid(
        row=7,
        column=0,
        sticky="ew",
        pady=5
    )

    history_frame.grid_columnconfigure(0, weight=1)

    history_columns = (
        "Sale ID",
        "Medicine",
        "Quantity",
        "Total Price",
        "Date"
    )

    history = ttk.Treeview(
        history_frame,
        columns=history_columns,
        show="headings",
        height=5
    )

    for column in history_columns:

        history.heading(
            column,
            text=column
        )

        history.column(
            column,
            width=150,
            anchor="center"
        )

    history.grid(
        row=0,
        column=0,
        sticky="ew"
    )

    history_scrollbar = ttk.Scrollbar(
        history_frame,
        orient="vertical",
        command=history.yview
    )

    history_scrollbar.grid(
        row=0,
        column=1,
        sticky="ns"
    )

    history.configure(
        yscrollcommand=history_scrollbar.set
    )

    # ==================================
    # 7. REFRESH REPORTS FUNCTION
    # ==================================

    def refresh_reports():

        connection = connect_db()
        cursor = connection.cursor()

        # Medicine count
        cursor.execute(
            "SELECT COUNT(*) FROM medicines"
        )

        medicine_count = cursor.fetchone()[0]

        # Total stock
        cursor.execute("""
            SELECT COALESCE(SUM(quantity), 0)
            FROM medicines
        """)

        total_stock = cursor.fetchone()[0]

        # Total revenue
        cursor.execute("""
            SELECT COALESCE(SUM(total_price), 0)
            FROM sales
        """)

        revenue = cursor.fetchone()[0]

        # Supplier count
        cursor.execute(
            "SELECT COUNT(*) FROM suppliers"
        )

        supplier_count = cursor.fetchone()[0]

        # Low stock
        cursor.execute("""
            SELECT medicine_id, medicine_name, quantity
            FROM medicines
            WHERE quantity <= 10
            ORDER BY quantity ASC
        """)

        low_stock = cursor.fetchall()

        # Expiry alerts
        cutoff_date = (
            date.today() + timedelta(days=30)
        ).isoformat()

        cursor.execute("""
            SELECT medicine_id, medicine_name,
                   expiry_date, quantity
            FROM medicines
            WHERE expiry_date <= ?
            ORDER BY expiry_date ASC
        """, (cutoff_date,))

        expiry_records = cursor.fetchall()

        connection.close()

        # Update statistics
        medicine_label.configure(
            text=f"Total Medicines\n{medicine_count}"
        )

        stock_label.configure(
            text=f"Total Stock\n{total_stock}"
        )

        sales_label.configure(
            text=f"Total Revenue\n{revenue:.2f} ETB"
        )

        supplier_label.configure(
            text=f"Total Suppliers\n{supplier_count}"
        )

        # Update low stock table
        for item in table.get_children():
            table.delete(item)

        for medicine in low_stock:

            table.insert(
                "",
                "end",
                values=medicine
            )

        # Update expiry table
        for item in expiry_table.get_children():
            expiry_table.delete(item)

        today = date.today()

        for medicine in expiry_records:

            expiry = date.fromisoformat(medicine[2])

            if expiry < today:
                status = "EXPIRED"
            else:
                status = "EXPIRING SOON"

            expiry_table.insert(
                "",
                "end",
                values=(
                    medicine[0],
                    medicine[1],
                    medicine[2],
                    medicine[3],
                    status
                )
            )

        # Update sales history
        for item in history.get_children():
            history.delete(item)

        for sale in get_sales()[:10]:

            history.insert(
                "",
                "end",
                values=(
                    sale[0],
                    sale[2],
                    sale[3],
                    f"{sale[5]:.2f} ETB",
                    sale[6]
                )
            )

    # ==================================
    # 8. REFRESH BUTTON
    # ==================================

    refresh_button = ctk.CTkButton(
        header,
        text="Refresh Reports",
        font=("Arial", 13, "bold"),
        fg_color="#159D8C",
        hover_color="#04574F",
        text_color="#FFFFFF",
        width=150,
        height=38,
        corner_radius=8,
        command=refresh_reports
    )

    refresh_button.grid(
        row=0,
        column=1,
        sticky="e",
        padx=5
    )

    # ==================================
    # 9. INITIAL REPORT DATA
    # ==================================

    refresh_reports()

    return page
