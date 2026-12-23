import customtkinter as ctk  # type: ignore[import-not-found]
from tkinter import ttk, messagebox
from supplier import (
    add_supplier,
    get_suppliers,
    search_supplier,
    update_supplier,
    delete_supplier)

def create_supplier_page(parent):

    page = ctk.CTkFrame(parent, fg_color="transparent")
    page.grid(row=0, column=0, sticky="nsew", padx=15, pady=10)

    page.grid_columnconfigure(0, weight=1)
    page.grid_rowconfigure(4, weight=1)

  	# createing the supplier management page heading
    title = ctk.CTkLabel(
        page,
        text="Supplier Management",
        font=("Arial", 26, "bold"))
    title.grid(row=0, column=0, sticky="w", pady=10)

    # createing the form for entering supplier information
    form = ctk.CTkFrame(page)
    form.grid(row=1, column=0, sticky="ew", pady=10)

    form.grid_columnconfigure((1, 3), weight=1)

    fields = [
        "Supplier ID",
        "Supplier Name",
        "Phone",
        "Email",
        "Address"]

    entries = {}

    for i, field in enumerate(fields):

        row = i // 2
        col = (i % 2) * 2

        ctk.CTkLabel(
            form,
            text=field
        ).grid(row=row, column=col, padx=10, pady=10)

        entry = ctk.CTkEntry(
            form,
            placeholder_text=f"Enter {field.lower()}")

        entry.grid(
            row=row,
            column=col + 1,
            padx=10,
            pady=10,
            sticky="ew")

        entries[field] = entry

   # clear all input fields and remove the current table selection
    def clear_form():

        for entry in entries.values():
            entry.delete(0, "end")

        table.selection_remove(table.selection())

   # retrieve and display supplier records in the table
    def display_suppliers(records=None):

        for item in table.get_children():
            table.delete(item)

        if records is None:
            records = get_suppliers()

        for supplier in records:
            table.insert("", "end", values=supplier)

   # collect and validate supplier information from the form
    def get_form_data():

        values = {
            field: entry.get().strip()
            for field, entry in entries.items()}

        required = [
            "Supplier ID",
            "Supplier Name",
            "Phone",
            "Address"]

        if any(not values[field] for field in required):
            messagebox.showwarning(
                "Missing Information",
                "Please fill in all required fields.")
            return None

        return values

 # register a new supplier using the entered form information
    def add_record():

        values = get_form_data()

        if values is None:
            return

        result = add_supplier(
            values["Supplier ID"],
            values["Supplier Name"],
            values["Phone"],
            values["Email"],
            values["Address"])

        if "successfully" in result:
            messagebox.showinfo("Success", result)
            display_suppliers()
            clear_form()
        else:
            messagebox.showerror("Error", result)

   # retrieve the selected supplier details and populate the form fields
    def select_record(event):
        del event
        selected = table.selection()

        if not selected:
            return

        record = table.item(selected[0], "values")

        for field, value in zip(fields, record):
            entries[field].delete(0, "end")
            entries[field].insert(0, str(value))

 	# validate and update the selected supplier information
    def update_record():

        values = get_form_data()

        if values is None:
            return

        selected = table.selection()

        if not selected:
            messagebox.showwarning(
                "Selection Required",
                "Select a supplier first.")
            return

        supplier_id = table.item(selected[0], "values")[0]

        if values["Supplier ID"] != supplier_id:
            messagebox.showwarning(
                "Invalid ID",
                "Supplier ID cannot be changed.")
            return

        result = update_supplier(
            supplier_id,
            values["Supplier Name"],
            values["Phone"],
            values["Email"],
            values["Address"])

        messagebox.showinfo("Result", result)

        display_suppliers()
        clear_form()

   # delete the selected supplier after user confirmation
    def delete_record():

        selected = table.selection()

        if not selected:
            messagebox.showwarning(
                "Selection Required",
                "Select a supplier first.")
            return

        supplier_id = table.item(selected[0], "values")[0]

        confirm = messagebox.askyesno(
            "Confirm Deletion",
            f"Delete supplier {supplier_id}?")

        if confirm:

            result = delete_supplier(supplier_id)

            messagebox.showinfo("Result", result)

            display_suppliers()
            clear_form()

    # search supplier records using an ID or name keyword
    def search_record():

        keyword = search_entry.get().strip()

        if not keyword:
            display_suppliers()
            return

        records = search_supplier(keyword)

        display_suppliers(records)

        if not records:
            messagebox.showinfo(
                "Search Result",
                "No matching supplier found.")

   # create action buttons for supplier management operations
    buttons = ctk.CTkFrame(page, fg_color="transparent")
    buttons.grid(row=2, column=0, sticky="ew", pady=10)

    ctk.CTkButton(
        buttons,
        text="Add Supplier",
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
        command=delete_record
    ).pack(side="left", padx=5)

    ctk.CTkButton(
        buttons,
        text="Clear",
        command=clear_form
    ).pack(side="left", padx=5)

   # create the supplier search field and search controls by using entry and frame widget
    search_frame = ctk.CTkFrame(page, fg_color="transparent")
    search_frame.grid(row=3, column=0, sticky="ew", pady=5)

    search_frame.grid_columnconfigure(0, weight=1)

    search_entry = ctk.CTkEntry(
        search_frame,
        placeholder_text="Search supplier by ID or name...")

    search_entry.grid(row=0, column=0, sticky="ew", padx=5)

    ctk.CTkButton(
        search_frame,
        text="Search",
        command=search_record
    ).grid(row=0, column=1, padx=5)

    ctk.CTkButton(
        search_frame,
        text="Show All",
        command=lambda: display_suppliers()
    ).grid(row=0, column=2, padx=5)

   # create a table to display registered supplier information
    table_frame = ctk.CTkFrame(page)
    table_frame.grid(row=4, column=0, sticky="nsew", pady=10)

    table_frame.grid_columnconfigure(0, weight=1)
    table_frame.grid_rowconfigure(0, weight=1)

    columns = (
        "ID",
        "Name",
        "Phone",
        "Email",
        "Address")

    table = ttk.Treeview(
        table_frame,
        columns=columns,
        show="headings")

    for column in columns:
        table.heading(column, text=column)
        table.column(column, width=150, anchor="center")

    table.grid(row=0, column=0, sticky="nsew")

    scrollbar = ttk.Scrollbar(
        table_frame,
        orient="vertical",
        command=table.yview)

    scrollbar.grid(row=0, column=1, sticky="ns")

    table.configure(yscrollcommand=scrollbar.set)

    table.bind(
        "<<TreeviewSelect>>",
        select_record)

    display_suppliers()
