
import customtkinter as ctk
from database import create_table
from medicine_page import create_medicine_page
from sales_page import create_sales_page
from supplier_page import create_supplier_page
from reports_page import create_reports_page
from dashboard import create_dashboard_page

# --------------------------------
# 1. APPLICATION SETTINGS
# --------------------------------

ctk.set_appearance_mode("dark")
ctk.set_default_color_theme("blue")

app = ctk.CTk()
app.title("Pharmacy Management System")
app.geometry("1100x700")
app.minsize(900, 600)

# Create database table when application starts
create_table()

# --------------------------------
# 2. MAIN WINDOW LAYOUT
# --------------------------------

app.grid_columnconfigure(1, weight=1)
app.grid_rowconfigure(0, weight=1)

# Sidebar
sidebar = ctk.CTkFrame(app, width=220, corner_radius=0)
sidebar.grid(row=0, column=0, sticky="nsew")
sidebar.grid_propagate(False)

# Main content area
main_area = ctk.CTkFrame(app, corner_radius=0)
main_area.grid(row=0, column=1, sticky="nsew", padx=10, pady=10)

main_area.grid_columnconfigure(0, weight=1)
main_area.grid_rowconfigure(1, weight=1)

# --------------------------------
# 3. SIDEBAR TITLE
# --------------------------------

logo = ctk.CTkLabel(
    sidebar,
    text="PHARMACY",
    font=("Arial", 25, "bold")
)
logo.pack(pady=(30, 5))

subtitle = ctk.CTkLabel(
    sidebar,
    text="Management System",
    font=("Arial", 13)
)
subtitle.pack(pady=(0, 35))

# --------------------------------
# 4. PAGE CONTENT
# --------------------------------

def show_page(page_name):

    # Remove previous page content
    for widget in main_area.winfo_children():
        widget.destroy()
    if page_name == "Medicines":
        create_medicine_page(main_area)
        return
    if page_name == "Sales":
        create_sales_page(main_area)
        return
    if page_name == "Suppliers":
        create_supplier_page(main_area)
        return
    if page_name == "Reports":
        create_reports_page(main_area)
        return
    if page_name == "Dashboard":
        create_dashboard_page(main_area)
        return
    # Page heading
    heading = ctk.CTkLabel(
        main_area,
        text=page_name,
        font=("Arial", 28, "bold")
    )
    heading.grid(row=0, column=0, sticky="w", padx=25, pady=25)

    # Dashboard page
    if page_name == "Dashboard":

        cards_frame = ctk.CTkFrame(
            main_area,
            fg_color="transparent"
        )
        cards_frame.grid(
            row=1, column=0,
            sticky="new",
            padx=20, pady=10
        )

        cards_frame.grid_columnconfigure(
            (0, 1), weight=1
        )

        card_names = [
            "Total Medicines",
            "Total Stock",
            "Low Stock",
            "Expired Medicines"
        ]

        for i, name in enumerate(card_names):

            card = ctk.CTkFrame(
                cards_frame,
                height=130,
                corner_radius=12
            )

            card.grid(
                row=i // 2,
                column=i % 2,
                padx=10,
                pady=10,
                sticky="nsew"
            )

            card.grid_propagate(False)

            label = ctk.CTkLabel(
                card,
                text=name,
                font=("Arial", 17, "bold")
            )
            label.pack(pady=(25, 5))

            number = ctk.CTkLabel(
                card,
                text="0",
                font=("Arial", 30, "bold")
            )
            number.pack()

        welcome = ctk.CTkLabel(
            main_area,
            text="Welcome to Pharmacy Management System",
            font=("Arial", 18)
        )
        welcome.grid(
            row=2, column=0,
            pady=30
        )

    else:

        message = ctk.CTkLabel(
            main_area,
            text=f"{page_name} section will be developed soon.",
            font=("Arial", 18)
        )

        message.grid(
            row=1, column=0,
            pady=50
        )


# --------------------------------
# 5. NAVIGATION BUTTONS
# --------------------------------

menu_items = [
    "Dashboard",
    "Medicines",
    "Sales",
    "Suppliers",
    "Reports"
]

for item in menu_items:

    button = ctk.CTkButton(
        sidebar,
        text=item,
        height=45,
        font=("Arial", 15),
        command=lambda name=item: show_page(name)
    )

    button.pack(
        fill="x",
        padx=15,
        pady=7
    )

# Exit button
exit_button = ctk.CTkButton(
    sidebar,
    text="Exit",
    height=40,
    fg_color="#9B3030",
    hover_color="#702020",
    command=app.destroy
)

exit_button.pack(
    side="bottom",
    fill="x",
    padx=15,
    pady=25
)

# --------------------------------
# 6. OPEN DASHBOARD
# --------------------------------

show_page("Dashboard")

# Run application
app.mainloop()
