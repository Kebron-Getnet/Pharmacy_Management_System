
import customtkinter as ctk
from tkinter import ttk, messagebox
from datetime import datetime

from medicine import (
    add_medicine,
    get_medicines,
    search_medicine,
    update_medicine,
    delete_medicine
)


def create_medicine_page(parent):

    # Main page container
    page = ctk.CTkFrame(parent, fg_color="transparent")
    page.grid(row=0, column=0, sticky="nsew", padx=15, pady=10)

    page.grid_columnconfigure(0, weight=1)
    page.grid_rowconfigure(4, weight=1)

    # Page heading
    title = ctk.CTkLabel(
        page,
        text="Medicine Management",
        font=("Arial", 26, "bold")
    )
    title.grid(row=0, column=0, sticky="w", pady=10)

    # -----------------------------
    # MEDICINE FORM
    # -----------------------------

    form = ctk.CTkFrame(page)
    form.grid(row=1, column=0, sticky="ew", pady=10)

    form.grid_columnconfigure((1, 3), weight=1)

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
            font=("Arial", 13)
        )
        label.grid(
            row=row,
            column=col,
            padx=10,
            pady=10,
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
                ]
            )

        else:

            entry = ctk.CTkEntry(
                form,
                placeholder_text=f"Enter {field.lower()}"
            )

        entry.grid(
            row=row,
            column=col + 1,
            padx=10,
            pady=10,
            sticky="ew"
        )

        entries[field] = entry

    # -----------------------------
    # CLEAR FORM
    # -----------------------------

    def clear_form():

        for entry in entries.values():
            entry.delete(0, "end")

        entries["Category"].set("")

        table.selection_remove(table.selection())

    # -----------------------------
    # DISPLAY MEDICINES
    # -----------------------------

    def display_medicines(records=None):

        for item in table.get_children():
            table.delete(item)

        if records is None:
            records = get_medicines()

        for medicine in records:
            table.insert("", "end", values=medicine)

    # -----------------------------
    # GET FORM DATA
    # -----------------------------

    def get_form_data():

        values = {
            field: entry.get().strip()
            for field, entry in entries.items()
        }

        if any(not value for value in values.values()):
            messagebox.showwarning(
                "Missing Information",
                "Please fill in all fields."
            )
            return None

        try:
            quantity = int(values["Quantity"])
            price = float(values["Unit Price"])

            if quantity < 0 or price < 0:
                raise ValueError

            datetime.strptime(
                values["Expiry Date"], "%Y-%m-%d"
            )

        except ValueError:
            messagebox.showerror(
                "Invalid Information",
                "Enter a valid quantity, price and expiry date.\n"
                "Expiry date format: YYYY-MM-DD."
            )
            return None

        return values, quantity, price

    # -----------------------------
    # ADD MEDICINE
    # -----------------------------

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

        if "successfully" in result:
            messagebox.showinfo("Success", result)
            display_medicines()
            clear_form()
        else:
            messagebox.showerror("Error", result)

    # -----------------------------
    # SELECT TABLE RECORD
    # -----------------------------

    def select_record(event):

        selected = table.selection()

        if not selected:
            return

        record = table.item(selected[0], "values")

        values = [
            record[0],
            record[1],
            record[2],
            record[3],
            record[4],
            record[5],
            record[6],
            record[7]
        ]

        for field, value in zip(fields, values):

            entries[field].delete(0, "end")
            entries[field].insert(0, str(value))

    # -----------------------------
    # UPDATE MEDICINE
    # -----------------------------

    def update_record():

        data = get_form_data()

        if data is None:
            return

        selected = table.selection()

        if not selected:
            messagebox.showwarning(
                "Selection Required",
                "Select a medicine from the table first."
            )
            return

        values, quantity, price = data

        medicine_id = table.item(
            selected[0], "values"
        )[0]

        # Prevent changing the primary key
        if values["Medicine ID"] != medicine_id:
            messagebox.showwarning(
                "Invalid ID",
                "Medicine ID cannot be changed during an update."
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

        if "successfully" in result:
            messagebox.showinfo("Success", result)
            display_medicines()
            clear_form()
        else:
            messagebox.showerror("Error", result)

    # -----------------------------
    # DELETE MEDICINE
    # -----------------------------

    def delete_record():

        selected = table.selection()

        if not selected:
            messagebox.showwarning(
                "Selection Required",
                "Select a medicine to delete."
            )
            return

        medicine_id = table.item(
            selected[0], "values"
        )[0]

        confirm = messagebox.askyesno(
            "Confirm Deletion",
            f"Are you sure you want to delete {medicine_id}?"
        )

        if confirm:

            result = delete_medicine(medicine_id)

            messagebox.showinfo("Result", result)

            display_medicines()
            clear_form()

    # -----------------------------
    # SEARCH MEDICINE
    # -----------------------------

    def search_record():

        keyword = search_entry.get().strip()

        if not keyword:
            display_medicines()
            return

        records = search_medicine(keyword)

        display_medicines(records)

        if not records:
            messagebox.showinfo(
                "Search Result",
                "No matching medicine found."
            )

    # -----------------------------
    # BUTTONS
    # -----------------------------

    buttons = ctk.CTkFrame(
        page,
        fg_color="transparent"
    )
    buttons.grid(row=2, column=0, sticky="ew", pady=10)

    ctk.CTkButton(
        buttons,
        text="Add Medicine",
        command=add_record
    ).pack(side="left", padx=5)

    ctk.CTkButton(
        buttons,
        text="Update",
        command=update_record
    ).pack(side="left", padx=5)

    ctk.CTkButton(
        buttons,
        text="Delete",
        fg_color="#9B3030",
        hover_color="#702020",
        command=delete_record
    ).pack(side="left", padx=5)

    ctk.CTkButton(
        buttons,
        text="Clear",
        command=clear_form
    ).pack(side="left", padx=5)

    # -----------------------------
    # SEARCH FIELD
    # -----------------------------

    search_frame = ctk.CTkFrame(
        page,
        fg_color="transparent"
    )
    search_frame.grid(row=3, column=0, sticky="ew", pady=5)

    search_frame.grid_columnconfigure(0, weight=1)

    search_entry = ctk.CTkEntry(
        search_frame,
        placeholder_text="Search by medicine ID or name..."
    )
    search_entry.grid(row=0, column=0, sticky="ew", padx=5)

    ctk.CTkButton(
        search_frame,
        text="Search",
        command=search_record,
        width=100
    ).grid(row=0, column=1, padx=5)

    ctk.CTkButton(
        search_frame,
        text="Show All",
        command=lambda: display_medicines(),
        width=100
    ).grid(row=0, column=2, padx=5)

    # -----------------------------
    # MEDICINE TABLE
    # -----------------------------

    table_frame = ctk.CTkFrame(page)
    table_frame.grid(
        row=4, column=0,
        sticky="nsew",
        pady=10
    )

    table_frame.grid_columnconfigure(0, weight=1)
    table_frame.grid_rowconfigure(0, weight=1)

    columns = (
        "ID", "Name", "Category", "Batch",
        "Quantity", "Price", "Expiry", "Supplier"
    )

    table = ttk.Treeview(
        table_frame,
        columns=columns,
        show="headings",
        height=10
    )

    for column in columns:

        table.heading(column, text=column)

        table.column(
            column,
            width=110,
            anchor="center"
        )

    table.grid(row=0, column=0, sticky="nsew")

    scrollbar = ttk.Scrollbar(
        table_frame,
        orient="vertical",
        command=table.yview
    )

    scrollbar.grid(row=0, column=1, sticky="ns")

    table.configure(yscrollcommand=scrollbar.set)

    table.bind(
        "<<TreeviewSelect>>",
        select_record
    )

    # Display existing records
    display_medicines()
