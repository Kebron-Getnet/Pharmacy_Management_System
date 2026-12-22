
import customtkinter as ctk
from datetime import datetime

# Import existing database and page functions
from database import create_table

from medicine_page import create_medicine_page
from sales_page import create_sales_page
from supplier_page import create_supplier_page
from reports_page import create_reports_page
from dashboard import create_dashboard_page


# ==================================
# 1. PHARMACARE COLORS
# ==================================

DARK_GREEN = "#04574F"
LIGHT_GREEN = "#159D8C"
WHITE = "#FFFFFF"
BACKGROUND = "#F3F4F6"
DARK_TEXT = "#222222"
GRAY="#777777"
BLACK= "#000000"



# ==================================
# 2. APPEARANCE SETTINGS
# ==================================

ctk.set_appearance_mode("light")
ctk.set_default_color_theme("green")


# ==================================
# 3. CREATE MAIN WINDOW
# ==================================

app = ctk.CTk()

app.title("PharmaCare - Pharmacy Management System")
app.geometry("1200x750")
app.minsize(1000, 600)

app.configure(fg_color=BACKGROUND)


# Create database tables
create_table()


# ==================================
# 4. SIDEBAR
# ==================================

sidebar = ctk.CTkFrame(
    app,
    width=220,
    fg_color=DARK_GREEN,
    corner_radius=0
)

sidebar.pack(side="left", fill="y")
sidebar.pack_propagate(False)


# Sidebar logo
logo = ctk.CTkLabel(
    sidebar,
    text="PharmaCare",
    font=("Segoe UI", 35, "bold"),
    text_color=WHITE
)

logo.pack(pady=(35, 10))


# Sidebar subtitle
subtitle = ctk.CTkLabel(
    sidebar,
    text="Pharmacy Management",
    font=("Segoe UI", 18, "bold"),
    text_color="#B2DFDB"
)

subtitle.pack(pady=(0, 35))


# ==================================
# 5. MAIN CONTENT AREA
# ==================================

main_area = ctk.CTkFrame(
    app,
    fg_color=BACKGROUND,
    corner_radius=0
)

main_area.pack(
    side="right",
    fill="both",
    expand=True
)


# ==================================
# 6. TOP NAVIGATION BAR
# ==================================

topbar = ctk.CTkFrame(
    main_area,
    height=70,
    fg_color=WHITE,
    corner_radius=0
)

topbar.pack(fill="x")
topbar.pack_propagate(False)


# Current page title
topbar_title = ctk.CTkLabel(
    topbar,
    text="Dashboard",
    font=("Arial", 22, "bold"),
    text_color=DARK_GREEN
)

topbar_title.pack(side="left", padx=30)


# Current date
current_date = datetime.now().strftime("%B %d, %Y") + " GC"

date_label = ctk.CTkLabel(
    topbar,
    text=current_date,
    font=("Arial", 25, "bold"),
    text_color=DARK_GREEN
)

date_label.pack(side="right", padx=30)



# ==================================
# 7. CENTRAL PAGE CONTAINER
# ==================================

page_container = ctk.CTkFrame(
    main_area,
    fg_color=BACKGROUND,
    corner_radius=2
)

page_container.pack(
    fill="both",
    expand=True
)


# ==================================
# 8. COLORS DICTIONARY
# ==================================

colors = {
    "background": BACKGROUND,
    "white": WHITE,
    "dark_text": DARK_TEXT,
    "gray": GRAY,
    "dark_green": DARK_GREEN
}


# ==================================
# 9. CENTRAL PAGE NAVIGATION
# ==================================

def show_page(page_name):

    global current_page

    # Update page title
    topbar_title.configure(text=page_name)

    # Remove previous central page
    for widget in page_container.winfo_children():
        widget.destroy()

    # Dashboard
    if page_name == "Dashboard":

        current_page = create_dashboard_page(
            page_container
        )

    # Medicines
    elif page_name == "Medicines":

        current_page = create_medicine_page(
            page_container
        )

    # Sales
    elif page_name == "Sales":

        current_page = create_sales_page(
            page_container
        )

    # Suppliers
    elif page_name == "Suppliers":

        current_page = create_supplier_page(
            page_container
        )

    # Reports
    elif page_name == "Reports":

        current_page = create_reports_page(
            page_container
        )



# ==================================
# 10. SIDEBAR NAVIGATION BUTTONS
# ==================================

menu_items = [
    "Dashboard",
    "Medicines",
    "Sales",
    "Suppliers",
    "Reports"
]

for item in menu_items:

    menu_button = ctk.CTkButton(
        sidebar,
        text="   " + item,
        height=43,
        width=190,
        anchor="w",

        fg_color=DARK_GREEN,
        hover_color=LIGHT_GREEN,

        text_color=WHITE,
        font=("Segoe UI", 14, "bold"),

        corner_radius=8,

        command=lambda name=item: show_page(name)
    )

    menu_button.pack(
        fill="x",
        padx=12,
        pady=5
    )


# ==================================
# 11. EXIT BUTTON
# ==================================

exit_button = ctk.CTkButton(
    sidebar,
    text="Exit",
    height=43,
    width=190,

    fg_color="#B83D3D",
    hover_color="#8B2020",

    text_color=WHITE,
    font=("Segoe UI", 14, "bold"),

    corner_radius=8,

    command=app.destroy
)

exit_button.pack(
    side="bottom",
    fill="x",
    padx=12,
    pady=25
)


# ==================================
# 12. DISPLAY INITIAL DASHBOARD
# ==================================

show_page("Dashboard")


# ==================================
# 13. RUN APPLICATION
# ==================================

app.mainloop()
