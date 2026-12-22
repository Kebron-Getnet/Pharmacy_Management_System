import customtkinter as ctk  # type: ignore[import-not-found]
from tkinter import ttk, messagebox
from sales import make_sale, get_sales
from medicine import get_medicines


def create_sales_page(parent):

    page = ctk.CTkFrame(parent, fg_color="transparent")
    page.grid(row=0, column=0, sticky="nsew", padx=15, pady=10)

    page.grid_columnconfigure(0, weight=1)
    page.grid_rowconfigure(3, weight=1)

    # create the sales management page heading
    title = ctk.CTkLabel(
        page,
        text="Sales Management",
        font=("Arial", 26, "bold"))
    title.grid(row=0, column=0, sticky="w", pady=15)

  # create the form for entering sales information
    form = ctk.CTkFrame(page)
    form.grid(row=1, column=0, sticky="ew", pady=10)

    form.grid_columnconfigure(1, weight=1)

 # create an input field for the medicine ID
    ctk.CTkLabel(
        form, text="Medicine ID:"
    ).grid(row=0, column=0, padx=15, pady=15)

    medicine_id = ctk.CTkEntry(
        form, placeholder_text="Enter medicine ID")
    medicine_id.grid(row=0, column=1, padx=15, pady=15, sticky="ew")

 #create an input field for the medicine quantity
    ctk.CTkLabel(
        form, text="Quantity:"
    ).grid(row=1, column=0, padx=15, pady=15)

    quantity = ctk.CTkEntry(
        form, placeholder_text="Enter quantity")
    quantity.grid(row=1, column=1, padx=15, pady=15, sticky="ew")

   # display medicine details and price information
    info = ctk.CTkLabel(
        form,
        text="Enter Medicine ID to view its information",
        font=("Arial", 14))
    info.grid(row=2, column=0, columnspan=2, pady=10)

   # validate inputs, check medicine availability, and calculate the total price
    def calculate_total():

        med_id = medicine_id.get().strip()

        try:
            qty = int(quantity.get())

            if qty <= 0:
                raise ValueError

        except ValueError:
            messagebox.showerror(
                "Invalid Quantity",
                "Enter a positive whole number.")
            return
        records = [
            m for m in get_medicines()
            if m[0] == med_id]

        if not records:
            messagebox.showerror(
                "Not Found",
                "Medicine not found.")
            return

        med = records[0]

        if qty > med[4]:
            messagebox.showwarning(
                "Insufficient Stock",
                f"Available quantity: {med[4]}")
            return

        total = qty * med[5]

        info.configure(
            text=(
                f"Medicine: {med[1]} | "
                f"Available: {med[4]} | "
                f"Unit Price: {med[5]:.2f} ETB | "
                f"Total: {total:.2f} ETB"))

  # create a button to calculate the total sales price
    ctk.CTkButton(
        form,
        text="Calculate Total",
        command=calculate_total
    ).grid(row=3, column=0, columnspan=2, pady=10)

  # create a table to display sales transaction records
    table_frame = ctk.CTkFrame(page)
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
        "Date")

    table = ttk.Treeview(
        table_frame,
        columns=columns,
        show="headings")

    for col in columns:
        table.heading(col, text=col)
        table.column(col, width=120, anchor="center")

    table.grid(row=0, column=0, sticky="nsew")

    def display_sales():

        for item in table.get_children():
            table.delete(item)

        for sale in get_sales():
            table.insert("", "end", values=sale)

   # validate inputs and process the medicine sale transaction
    def complete_sale():

        med_id = medicine_id.get().strip()

        try:
            qty = int(quantity.get())

            if qty <= 0:
                raise ValueError

        except ValueError:
            messagebox.showerror(
                "Invalid Quantity",
                "Enter a positive whole number.")
            return

        confirm = messagebox.askyesno(
            "Confirm Sale",
            f"Confirm sale of {qty} units of {med_id}?")

        if confirm:

            result = make_sale(med_id, qty)

            if result.startswith("Sale successful"):

                messagebox.showinfo("Success", result)

                medicine_id.delete(0, "end")
                quantity.delete(0, "end")

                info.configure(
                    text="Enter Medicine ID to view its information")

                display_sales()

            else:
                messagebox.showerror("Sale Failed", result)

    ctk.CTkButton(
        form,
        text="Complete Sale",
        fg_color="#16834A",
        hover_color="#106337",
        command=complete_sale
    ).grid(row=4, column=0, columnspan=2, pady=15)
 #load and display all existing sales records in the sales history table
    display_sales()
