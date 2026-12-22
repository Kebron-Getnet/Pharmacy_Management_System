import customtkinter as ctk  # type: ignore[import-not-found]
from datetime import datetime

# 1. import existing function from existing file
from database import create_table
from medicine_page import create_medicine_page
from sales_page import create_sales_page
from supplier_page import create_supplier_page
from reports_page import create_reports_page
from dashboard import create_dashboard_page

# 2. pharmacare page Overall COLORS
DARK_GREEN = "#04574F"
LIGHT_GREEN = "#159D8C"
WHITE = "#FFFFFF"
BACKGROUND = "#F3F6F5"
DARK_TEXT = "#263238"
GRAY = "#77817F"

# 3. appreance  setting
ctk.set_appearance_mode("light")
ctk.set_default_color_theme("green")

# 4. creating main window application application by using app variable
app = ctk.CTk()
app.title("PharmaCare - Pharmacy Management System")
app.geometry("1200x750")
app.minsize(1000, 600)
app.configure(fg_color=BACKGROUND)

# calling create table function from database file
create_table()

# 5. creating sidbar frame by using frame widget
sidebar = ctk.CTkFrame(
    app,
    width=220,
    fg_color=DARK_GREEN,
    corner_radius=0
)
sidebar.pack(side="left", fill="y")
sidebar.pack_propagate(False)

# Sidebar logo text by using label widget
logo = ctk.CTkLabel(
    sidebar,
    text="PharmaCare",
    font=("Segoe UI", 34, "bold"),
    text_color=WHITE
)
logo.pack(pady=(35, 8))

# Sidebar subtitle under main logo text
subtitle = ctk.CTkLabel(
    sidebar,
    text="PHARMACY MANAGEMENT",
    font=("Segoe UI", 14, "bold"),
    text_color="#B2DFDB"
)
subtitle.pack(pady=(0, 35))

# 6. main content area of the hole application window
main_area = ctk.CTkFrame(
    app,
    fg_color=BACKGROUND,
    corner_radius=0
)
main_area.pack(
    side="right",
    fill="both",
    expand=True)

# 7.top navigation bar frame
topbar = ctk.CTkFrame(
    main_area,
    height=70,
    fg_color=WHITE,
    corner_radius=0)

topbar.pack(fill="x")
topbar.pack_propagate(False)

# Current page title 
topbar_title = ctk.CTkLabel(
    topbar,
    text="Dashboard",
    font=("Segoe UI", 25, "bold"),
    text_color=DARK_GREEN
)
topbar_title.pack(side="left", padx=30)

# Current date updated every day 
current_date = datetime.now().strftime("%B %d, %Y")
date_label = ctk.CTkLabel(
    topbar,
    text=current_date,
    font=("Segoe UI", 18, "bold"),
    text_color=DARK_GREEN
)
date_label.pack(side="right", padx=30)

# 8. central page continer 
page_container = ctk.CTkFrame(
    main_area,
    fg_color=BACKGROUND,
    corner_radius=0
)
page_container.pack(
    fill="both",
    expand=True)

# 9.central page navigation 
current_page = None
def show_page(page_name):
    global current_page
    topbar_title.configure(text=page_name)

   # Remove all existing widgets from the page container before displaying new content.
    for widget in page_container.winfo_children():
        widget.destroy()
        
   #selection statment for getting the appropriate page
    
    if page_name == "Dashboard":
        current_page = create_dashboard_page(page_container)
        
    elif page_name == "Medicines":
         current_page = create_medicine_page(page_container)

    elif page_name == "Sales":

        current_page = create_sales_page(page_container )

    elif page_name == "Suppliers":

        current_page = create_supplier_page(page_container)

    elif page_name == "Reports":

        current_page = create_reports_page(page_container)

# 10. sidebar  navigation buttons by using button widget and diffrent icons

menu_items = [
    ("▦", "Dashboard"),
    ("💊", "Medicines"),
    ("🛒", "Sales"),
    ("🚚", "Suppliers"),
    ("📊", "Reports")]

for icon, item in menu_items:
     menu_button = ctk.CTkButton(
        sidebar,
        text=f"   {icon}     {item}",
        height=45,
        width=195,
        anchor="w",

        fg_color=DARK_GREEN,
        hover_color=LIGHT_GREEN,

        text_color=WHITE,
        font=("Segoe UI", 14, "bold"),

        corner_radius=8,
        command=lambda name=item: show_page(name))

     menu_button.pack(
        fill="x",
        padx=12,
        pady=5 )

# Create an Exit button in the sidebar that closes the entire application when clicked

exit_button = ctk.CTkButton(
    sidebar,
    text="   ✕     Exit",
    height=43,
    width=190,

    fg_color="#B83D3D",
    hover_color="#8B2020",

    text_color=WHITE,
    font=("Segoe UI", 14, "bold"),

    corner_radius=8,

    command=app.destroy)

exit_button.pack(
    side="bottom",
    fill="x",
    padx=12,
    pady=25)

# Display the Dashboard page automatically when the application starts.

show_page("Dashboard")


'''Start the application's main event loop to keep the window running
 and respond to user interactions such as clicks and keyboard input.'''

app.mainloop()
