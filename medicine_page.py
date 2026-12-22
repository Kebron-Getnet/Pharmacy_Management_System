

import customtkinter as ctk
from tkinter import ttk
from datetime import datetime

from medicine import (
    add_medicine,
    get_medicines,
    search_medicine,
    update_medicine,
    delete_medicine
)

# ==========================================
# CUSTOM GREEN AND WHITE MESSAGE BOX
# ==========================================

def show_message(parent, title, message, message_type="info"):

    window = parent.winfo_toplevel()
    window.update_idletasks()

    popup = ctk.CTkToplevel(window)
    popup.title(title)
    popup.geometry("400x220")
    popup.resizable(False, False)
    popup.configure(fg_color="#FFFFFF")
    popup.transient(window)

    # Center popup over the main window
    x = window.winfo_rootx() + (
        window.winfo_width() - 400
    ) // 2

    y = window.winfo_rooty() + (
        window.winfo_height() - 220
    ) // 2

    popup.geometry(f"400x220+{x}+{y}")

    # Header
    header = ctk.CTkFrame(
        popup,
        fg_color="#003D36",
        corner_radius=0,
        height=55
    )
    header.pack(fill="x")
    header.pack_propagate(False)

    ctk.CTkLabel(
        header,
        text=title,
        font=("Segoe UI", 20, "bold"),
        text_color="#000000"
    ).pack(expand=True)

    # Message
    ctk.CTkLabel(
        popup,
        text=message,
        font=("Segoe UI", 14),
        text_color="#263238",
        wraplength=350
    ).pack(pady=25, padx=15)

    button_frame = ctk.CTkFrame(
        popup,
        fg_color="transparent"
    )
    button_frame.pack(pady=5)

    result = {"value": False}

    def close_popup():
        popup.destroy()

    if message_type == "yesno":

        def confirm():
            result["value"] = True
            close_popup()

        ctk.CTkButton(
            button_frame,
            text="Yes",
            width=100,
            fg_color="#159D8C",
            hover_color="#003D36",
            text_color="BLACK",
            command=confirm
        ).pack(side="left", padx=10)

        ctk.CTkButton(
            button_frame,
            text="No",
            width=100,
            fg_color="#64748B",
            hover_color="#475569",
            text_color="BLACK",
            command=close_popup
        ).pack(side="left", padx=10)

    else:

        ctk.CTkButton(
            button_frame,
            text="OK",
            width=120,
            fg_color="#159D8C",
            hover_color="#003D36",
            text_color="BLACK",
            command=close_popup
        ).pack()

    # Make popup modal and keep it above the parent
    popup.grab_set()
    popup.lift()
    popup.focus_force()

    window.wait_window(popup)

    return result["value"]

# ==========================================
# MEDICINE MANAGEMENT PAGE
# ==========================================

def create_medicine_page(parent):

    # Color palette
    LIGHT_GREEN = "#E8F5E9"
    FORM_GRAY = "#F3F4F6"
    DARK_GREEN = "#003D36"
    GREEN = "#159D8C"
    WHITE = "#FFFFFF"
    DARK_TEXT = "#263238"
    GRAY = "#64748B"
    RED = "#DC5656"
    BLACK="#000000"

    # Main page
    page = ctk.CTkFrame(
        parent,
        fg_color=LIGHT_GREEN,
        corner_radius=15
    )

    page.grid(
        row=0,
        column=0,
        sticky="nsew",
        padx=15,
        pady=10
    )

    parent.grid_rowconfigure(0, weight=1)
    parent.grid_columnconfigure(0, weight=1)

    page.grid_columnconfigure(0, weight=1)
    page.grid_rowconfigure(4, weight=1)

    # ======================================
    # PAGE TITLE
    # ======================================

    title = ctk.CTkLabel(
        page,
        text="Medicine Management",
        font=("Segoe UI", 27, "bold"),
        text_color=DARK_GREEN
    )

    title.grid(
        row=0,
        column=0,
        sticky="w",
        padx=15,
        pady=15
    )

    # ======================================
    # MEDICINE FORM
    # ======================================

    form = ctk.CTkFrame(
        page,
        fg_color=FORM_GRAY,
        corner_radius=15,
        border_width=1,
        border_color="#D1D5DB"
    )

    form.grid(
        row=1,
        column=0,
        sticky="ew",
        padx=10,
        pady=10
    )

    form.grid_columnconfigure(
        (1, 3),
        weight=1
    )

    fields = [
        "Medicine ID",
        "Medicine Name",
        "Category",
        "Batch Number",
        "Quantity",
        "Unit Price",
        "Expiry Date",
        "Supplier"
    ]

    entries = {}

    for i, field in enumerate(fields):

        row = i // 2
        col = (i % 2) * 2

        label = ctk.CTkLabel(
            form,
            text=field,
            font=("Segoe UI", 13, "bold"),
            text_color=DARK_TEXT
        )

        label.grid(
            row=row,
            column=col,
            padx=12,
            pady=12,
            sticky="w"
        )

        if field == "Category":

            entry = ctk.CTkComboBox(
                form,
                values=[
                    "Tablet",
                    "Capsule",
                    "Syrup",
                    "Injection",
                    "Cream",
                    "Other"
                ],
                height=38,
                corner_radius=8,
                fg_color=WHITE,
                border_color=GREEN,
                button_color=GREEN,
                button_hover_color=DARK_GREEN,
                text_color=DARK_TEXT,
                dropdown_fg_color=WHITE,
                dropdown_text_color=DARK_TEXT
            )

            entry.set("")

        else:

            entry = ctk.CTkEntry(
                form,
                height=38,
                corner_radius=8,
                fg_color=WHITE,
                border_color="#B0BEC5",
                text_color=DARK_TEXT,
                placeholder_text=f"Enter {field.lower()}",
                placeholder_text_color=GRAY
            )

        entry.grid(
            row=row,
            column=col + 1,
            padx=12,
            pady=12,
            sticky="ew"
        )

        entries[field] = entry

    # ======================================
    # CLEAR FORM
    # ======================================

    def clear_form():

        for field, entry in entries.items():

            if field == "Category":
                entry.set("")
            else:
                entry.delete(0, "end")

        table.selection_remove(
            table.selection()
        )

    # ======================================
    # DISPLAY MEDICINES
    # ======================================

    def display_medicines(records=None):

        for item in table.get_children():
            table.delete(item)

        if records is None:
            records = get_medicines()

        for medicine in records:

            table.insert(
                "",
                "end",
                values=medicine
            )

    # ======================================
    # VALIDATE FORM DATA
    # ======================================

    def get_form_data():

        values = {
            field: entry.get().strip()
            for field, entry in entries.items()
        }

        # Check empty fields
        if any(not value for value in values.values()):

            show_message(
                page,
                "Missing Information",
                "Please fill in all fields.",
                "warning"
            )

            return None

        try:

            quantity = int(values["Quantity"])
            price = float(values["Unit Price"])

            if quantity < 0 or price < 0:
                raise ValueError

            # Accept dates such as 2023-4-7
            expiry = datetime.strptime(
                values["Expiry Date"],
                "%d-%m-%Y"
            ).date()

            # Save date in standard format
            values["Expiry Date"] = expiry.isoformat()

        except ValueError:

            show_message(
                page,
                "Invalid Information",
                "Enter a valid quantity and price.\n"
                "Expiry date format: DD-MM-YYYY.\n"
                "Example: 07-04-2026.",
                "error"
            )

            return None

        return values, quantity, price

    # ======================================
    # ADD MEDICINE
    # ======================================

    def add_record():

        data = get_form_data()

        if data is None:
            return

        values, quantity, price = data

        result = add_medicine(
            values["Medicine ID"],
            values["Medicine Name"],
            values["Category"],
            values["Batch Number"],
            quantity,
            price,
            values["Expiry Date"],
            values["Supplier"]
        )

        if "successfully" in str(result).lower():

            show_message(
                page,
                "Success",
                str(result)
            )

            display_medicines()
            clear_form()

        else:

            show_message(
                page,
                "Error",
                str(result),
                "error"
            )

    # ======================================
    # SELECT MEDICINE FROM TABLE
    # ======================================

    def select_record(event):

        selected = table.selection()

        if not selected:
            return

        record = table.item(
            selected[0],
            "values"
        )

        for field, value in zip(fields, record):

            if field == "Category":
                entries[field].set(str(value))

            else:
                entries[field].delete(0, "end")
                entries[field].insert(0, str(value))

    # ======================================
    # UPDATE MEDICINE
    # ======================================

    def update_record():

        selected = table.selection()

        if not selected:

            show_message(
                page,
                "Selection Required",
                "Select a medicine from the table first.",
                "warning"
            )

            return

        data = get_form_data()

        if data is None:
            return

        values, quantity, price = data

        medicine_id = table.item(
            selected[0],
            "values"
        )[0]

        # Prevent changing medicine ID
        if values["Medicine ID"] != medicine_id:

            show_message(
                page,
                "Invalid ID",
                "Medicine ID cannot be changed during an update.",
                "warning"
            )

            return

        result = update_medicine(
            medicine_id,
            values["Medicine Name"],
            values["Category"],
            values["Batch Number"],
            quantity,
            price,
            values["Expiry Date"],
            values["Supplier"]
        )

        if "successfully" in str(result).lower():

            show_message(
                page,
                "Success",
                str(result)
            )

            display_medicines()
            clear_form()

        else:

            show_message(
                page,
                "Error",
                str(result),
                "error"
            )

    # ======================================
    # DELETE MEDICINE
    # ======================================

    def delete_record():

        selected = table.selection()

        if not selected:

            show_message(
                page,
                "Selection Required",
                "Select a medicine to delete.",
                "warning"
            )

            return

        medicine_id = table.item(
            selected[0],
            "values"
        )[0]

        confirm = show_message(
            page,
            "Confirm Deletion",
            f"Are you sure you want to delete {medicine_id}?",
            "yesno"
        )

        if confirm:

            result = delete_medicine(medicine_id)

            show_message(
                page,
                "Result",
                str(result)
            )

            display_medicines()
            clear_form()

    # ======================================
    # SEARCH MEDICINE
    # ======================================

    def search_record():

        keyword = search_entry.get().strip()

        if not keyword:

            display_medicines()
            return

        records = search_medicine(keyword)

        display_medicines(records)

        if not records:

            show_message(
                page,
                "Search Result",
                "No matching medicine found."
            )

    # ======================================
    # ACTION BUTTONS
    # ======================================

    buttons = ctk.CTkFrame(
        page,
        fg_color="transparent"
    )

    buttons.grid(
        row=2,
        column=0,
        sticky="ew",
        padx=10,
        pady=10
    )

    ctk.CTkButton(
        buttons,
        text="Add Medicine",
        width=130,
        height=40,
        corner_radius=9,
        fg_color=GREEN,
        hover_color=DARK_GREEN,
        text_color=WHITE,
        font=("Segoe UI", 13, "bold"),
        command=add_record
    ).pack(side="left", padx=5)

    ctk.CTkButton(
        buttons,
        text="Update",
        width=110,
        height=40,
        corner_radius=9,
        fg_color=DARK_GREEN,
        hover_color="#105E53",
        text_color=WHITE,
        command=update_record
    ).pack(side="left", padx=5)

    ctk.CTkButton(
        buttons,
        text="Delete",
        width=110,
        height=40,
        corner_radius=9,
        fg_color=RED,
        hover_color="#B83D3D",
        text_color=WHITE,
        command=delete_record
    ).pack(side="left", padx=5)

    ctk.CTkButton(
        buttons,
        text="Clear",
        width=100,
        height=40,
        corner_radius=9,
        fg_color=GRAY,
        hover_color="#475569",
        text_color=WHITE,
        command=clear_form
    ).pack(side="left", padx=5)

    # ======================================
    # SEARCH FIELD
    # ======================================

    search_frame = ctk.CTkFrame(
        page,
        fg_color="transparent"
    )

    search_frame.grid(
        row=3,
        column=0,
        sticky="ew",
        padx=10,
        pady=5
    )

    search_frame.grid_columnconfigure(
        0,
        weight=1
    )

    search_entry = ctk.CTkEntry(
        search_frame,
        height=40,
        corner_radius=9,
        fg_color=WHITE,
        border_color=GREEN,
        text_color=DARK_TEXT,
        placeholder_text="Search by medicine ID or name...",
        placeholder_text_color=GRAY
    )

    search_entry.grid(
        row=0,
        column=0,
        sticky="ew",
        padx=5
    )

    ctk.CTkButton(
        search_frame,
        text="Search",
        width=100,
        height=40,
        fg_color=GREEN,
        hover_color=DARK_GREEN,
        command=search_record
    ).grid(
        row=0,
        column=1,
        padx=5
    )

    ctk.CTkButton(
        search_frame,
        text="Show All",
        width=100,
        height=40,
        fg_color=DARK_GREEN,
        hover_color="#105E53",
        command=lambda: display_medicines()
    ).grid(
        row=0,
        column=2,
        padx=5
    )

    # ======================================
    # MEDICINE TABLE
    # ======================================

    table_frame = ctk.CTkFrame(
        page,
        fg_color=WHITE,
        corner_radius=10
    )

    table_frame.grid(
        row=4,
        column=0,
        sticky="nsew",
        padx=10,
        pady=10
    )

    table_frame.grid_columnconfigure(
        0,
        weight=1
    )

    table_frame.grid_rowconfigure(
        0,
        weight=1
    )

    columns = (
        "ID",
        "Name",
        "Category",
        "Batch",
        "Quantity",
        "Price",
        "Expiry",
        "Supplier"
    )

    # Style the Treeview
    style = ttk.Style()

    style.theme_use("clam")

    style.configure(
        "Treeview",
        background="#FFFFFF",
        foreground="#263238",
        rowheight=32,
        fieldbackground="#FFFFFF",
        font=("Segoe UI", 10)
    )

    style.configure(
        "Treeview.Heading",
        background="#003D36",
        foreground="#FFFFFF",
        font=("Segoe UI", 10, "bold"),
        padding=8
    )

    style.map(
        "Treeview",
        background=[("selected", "#159D8C")],
        foreground=[("selected", "#FFFFFF")]
    )

    table = ttk.Treeview(
        table_frame,
        columns=columns,
        show="headings",
        height=10
    )

    for column in columns:

        table.heading(
            column,
            text=column
        )

        table.column(
            column,
            width=120,
            minwidth=90,
            anchor="center"
        )

    table.grid(
        row=0,
        column=0,
        sticky="nsew"
    )

    # Vertical scrollbar
    scrollbar = ttk.Scrollbar(
        table_frame,
        orient="vertical",
        command=table.yview
    )

    scrollbar.grid(
        row=0,
        column=1,
        sticky="ns"
    )

    table.configure(
        yscrollcommand=scrollbar.set
    )

    # Horizontal scrollbar
    horizontal_scrollbar = ttk.Scrollbar(
        table_frame,
        orient="horizontal",
        command=table.xview
    )

    horizontal_scrollbar.grid(
        row=1,
        column=0,
        sticky="ew"
    )

    table.configure(
        xscrollcommand=horizontal_scrollbar.set
    )

    table.bind(
        "<<TreeviewSelect>>",
        select_record
    )

    # Load existing medicine records
    display_medicines()