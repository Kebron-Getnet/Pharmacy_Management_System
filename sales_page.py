

import customtkinter as ctk
from tkinter import ttk, messagebox

from sales import make_sale, get_sales
from medicine import get_medicines

def create_sales_page(parent):

    # Color palette
    DARK_GREEN = "#003D36"
    LIGHT_GREEN = "#E8F5E9"
    GREEN = "#159D8C"
    HOVER_GREEN = "#00695C"
    WHITE = "#FFFFFF"
    DARK_TEXT = "#263238"

    page = ctk.CTkFrame(parent, fg_color=LIGHT_GREEN)
    page.grid(row=0, column=0, sticky="nsew", padx=15, pady=10)

    page.grid_columnconfigure(0, weight=1)
    page.grid_rowconfigure(3, weight=1)

    # Page heading
    title = ctk.CTkLabel(
        page,
        text="Sales Management",
        font=("Arial", 26, "bold"),
        text_color=DARK_GREEN
    )
    title.grid(row=0, column=0, sticky="w", pady=15)

    # Sales form
    form = ctk.CTkFrame(
        page,
        fg_color=WHITE,
        corner_radius=15,
        border_width=1,
        border_color="#B7DCC5"
    )
    form.grid(row=1, column=0, sticky="ew", pady=10)

    form.grid_columnconfigure(1, weight=1)

    # Medicine ID
    ctk.CTkLabel(
        form,
        text="Medicine ID:",
        font=("Segoe UI", 14, "bold"),
        text_color=DARK_GREEN
    ).grid(row=0, column=0, padx=15, pady=15)

    medicine_id = ctk.CTkEntry(
        form,
        placeholder_text="Enter medicine ID",
        fg_color="#F1F8F3",
        text_color=DARK_TEXT,
        border_color=GREEN,
        height=35
    )
    medicine_id.grid(row=0, column=1, padx=15, pady=15, sticky="ew")

    # Quantity
    ctk.CTkLabel(
        form,
        text="Quantity:",
        font=("Segoe UI", 14, "bold"),
        text_color=DARK_GREEN
    ).grid(row=1, column=0, padx=15, pady=15)

    quantity = ctk.CTkEntry(
        form,
        placeholder_text="Enter quantity",
        fg_color="#F1F8F3",
        text_color=DARK_TEXT,
        border_color=GREEN,
        height=35
    )
    quantity.grid(row=1, column=1, padx=15, pady=15, sticky="ew")

    # Medicine information
    info = ctk.CTkLabel(
        form,
        text="Enter Medicine ID to view its information",
        font=("Arial", 14),
        text_color=DARK_GREEN
    )
    info.grid(row=2, column=0, columnspan=2, pady=10)

    # Calculate price
    def calculate_total():

        med_id = medicine_id.get().strip()

        try:
            qty = int(quantity.get())

            if qty <= 0:
                raise ValueError

        except ValueError:
            messagebox.showerror(
                "Invalid Quantity",
                "Enter a positive whole number."
            )
            return

        records = [
            m for m in get_medicines()
            if m[0] == med_id
        ]

        if not records:
            messagebox.showerror(
                "Not Found",
                "Medicine not found."
            )
            return

        med = records[0]

        if qty > med[4]:
            messagebox.showwarning(
                "Insufficient Stock",
                f"Available quantity: {med[4]}"
            )
            return

        total = qty * med[5]

        info.configure(
            text=(
                f"Medicine: {med[1]} | "
                f"Available: {med[4]} | "
                f"Unit Price: {med[5]:.2f} ETB | "
                f"Total: {total:.2f} ETB"
            )
        )

    # Calculate button
    ctk.CTkButton(
        form,
        text="Calculate Total",
        height=38,
        fg_color=DARK_GREEN,
        hover_color=HOVER_GREEN,
        text_color=WHITE,
        font=("Segoe UI", 13, "bold"),
        command=calculate_total
    ).grid(row=3, column=0, columnspan=2, pady=10)

    # Sales history table
    table_frame = ctk.CTkFrame(
        page,
        fg_color=WHITE,
        corner_radius=15
    )
    table_frame.grid(row=3, column=0, sticky="nsew", pady=15)

    table_frame.grid_columnconfigure(0, weight=1)
    table_frame.grid_rowconfigure(0, weight=1)

    columns = (
        "Sale ID",
        "Medicine ID",
        "Medicine",
        "Quantity",
        "Unit Price",
        "Total",
        "Date"
    )

    # Table styling
    style = ttk.Style()
    style.theme_use("clam")

    style.configure(
        "Treeview",
        background=WHITE,
        foreground=DARK_TEXT,
        rowheight=32,
        fieldbackground=WHITE,
        font=("Segoe UI", 11)
    )

    style.configure(
        "Treeview.Heading",
        background=DARK_GREEN,
        foreground=WHITE,
        font=("Segoe UI", 11, "bold"),
        padding=8
    )

    style.map(
        "Treeview",
        background=[("selected", GREEN)],
        foreground=[("selected", WHITE)]
    )

    table = ttk.Treeview(
        table_frame,
        columns=columns,
        show="headings"
    )

    for col in columns:
        table.heading(col, text=col)
        table.column(col, width=120, anchor="center")

    table.grid(row=0, column=0, sticky="nsew")

    # Display sales
    def display_sales():

        for item in table.get_children():
            table.delete(item)

        for sale in get_sales():
            table.insert("", "end", values=sale)

    # Complete sale
    def complete_sale():

        med_id = medicine_id.get().strip()

        try:
            qty = int(quantity.get())

            if qty <= 0:
                raise ValueError

        except ValueError:
            messagebox.showerror(
                "Invalid Quantity",
                "Enter a positive whole number."
            )
            return

        confirm = messagebox.askyesno(
            "Confirm Sale",
            f"Confirm sale of {qty} units of {med_id}?"
        )

        if confirm:

            result = make_sale(med_id, qty)

            if result.startswith("Sale successful"):

                messagebox.showinfo("Success", result)

                medicine_id.delete(0, "end")
                quantity.delete(0, "end")

                info.configure(
                    text="Enter Medicine ID to view its information"
                )

                display_sales()

            else:
                messagebox.showerror("Sale Failed", result)

    # Complete sale button
    ctk.CTkButton(
        form,
        text="Complete Sale",
        height=40,
        fg_color=GREEN,
        hover_color=HOVER_GREEN,
        text_color=WHITE,
        font=("Segoe UI", 14, "bold"),
        command=complete_sale
    ).grid(row=4, column=0, columnspan=2, pady=15)

    display_sales()
