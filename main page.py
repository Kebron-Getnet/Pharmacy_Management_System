import customtkinter as ctk
from database import create_table
from medicine_page import create_medicine_page
from sales_page import create_sales_page
from supplier_page import create_supplier_page
from reports_page import create_reports_page
from dashboard import create_dashboard_page

# -------------------------------
# APPEARANCE SETTINGS
# -------------------------------

ctk.set_appearance_mode("light")
ctk.set_default_color_theme("green")

# Color palette
BG = "#E8F5E9"
SIDEBAR = "#003D36"
BUTTON_COLOR = "#159D8C"
HOVER_COLOR = "#00695C"
WHITE = "#FFFFFF"
TEXT_COLOR = "#FFFFFF"

# -------------------------------
# MAIN APPLICATION WINDOW
# -------------------------------

app = ctk.CTk()

app.title("PharmaCare - Pharmacy Management System")
app.geometry("1100x700")
app.minsize(900, 600)

app.configure(fg_color=BG)

# Create database tables
create_table()

# Make main window expandable
app.grid_rowconfigure(0, weight=1)
app.grid_columnconfigure(1, weight=1)

# -------------------------------
# SIDEBAR
# -------------------------------

sidebar = ctk.CTkFrame(
    app,
    width=220,
    corner_radius=0,
    fg_color=SIDEBAR
)

sidebar.grid(
    row=0,
    column=0,
    sticky="ns"
)

sidebar.grid_propagate(False)

# Application logo
logo = ctk.CTkLabel(
    sidebar,
    text="PharmaCare",
    font=("Segoe UI", 25, "bold"),
    text_color=WHITE
)

logo.pack(pady=(30, 5), padx=15)

# Sidebar subtitle
subtitle = ctk.CTkLabel(
    sidebar,
    text="Pharmacy Management",
    font=("Segoe UI", 11),
    text_color="#B2DFDB"
)

subtitle.pack(pady=(0, 30))

# -------------------------------
# MAIN CONTENT AREA
# -------------------------------

main_area = ctk.CTkFrame(
    app,
    fg_color=BG,
    corner_radius=0
)

main_area.grid(
    row=0,
    column=1,
    sticky="nsew",
    padx=10,
    pady=10
)

main_area.grid_rowconfigure(0, weight=1)
main_area.grid_columnconfigure(0, weight=1)

# -------------------------------
# PAGE NAVIGATION FUNCTION
# -------------------------------

def show_page(page_name):

    # Remove the previous page
    for widget in main_area.winfo_children():
        widget.destroy()

    # Open the selected page
    if page_name == "Dashboard":
        create_dashboard_page(main_area)

    elif page_name == "Medicines":
        create_medicine_page(main_area)

    elif page_name == "Sales":
        create_sales_page(main_area)

    elif page_name == "Suppliers":
        create_supplier_page(main_area)

    elif page_name == "Reports":
        create_reports_page(main_area)

# -------------------------------
# SIDEBAR MENU BUTTONS
# -------------------------------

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
        width=185,
        corner_radius=10,

        fg_color=BUTTON_COLOR,
        hover_color=HOVER_COLOR,

        text_color=WHITE,
        font=("Segoe UI", 14, "bold"),

        anchor="w",

        command=lambda name=item: show_page(name)
    )

    button.pack(
        padx=15,
        pady=7
    )

# -------------------------------
# EXIT BUTTON
# -------------------------------

exit_button = ctk.CTkButton(
    sidebar,
    text="Exit",
    height=45,
    width=185,
    corner_radius=10,

    fg_color="#B83D3D",
    hover_color="#8B2020",

    text_color=WHITE,
    font=("Segoe UI", 14, "bold"),

    command=app.destroy
)

exit_button.pack(
    side="bottom",
    padx=15,
    pady=25
)

# -------------------------------
# START APPLICATION
# -------------------------------

show_page("Dashboard")

app.mainloop()

