
import customtkinter as ctk
from datetime import datetime

from database import create_table

from medicine_page import create_medicine_page
from sales_page import create_sales_page
from supplier_page import create_supplier_page
from reports_page import create_reports_page
from dashboard import create_dashboard_page


def run_app(root):

    #removing all login widgets before loading the main pharmacy application
    for widget in root.winfo_children():
        widget.destroy()
    root.title("PharmaCare - Pharmacy Management System")
    root.geometry("1200x750")
    root.minsize(1000, 600)

    #this handles user logout by clearing the current session and reruns to the login screen
    def logout():
        from login_ui import show_login
        for widget in root.winfo_children():
            widget.destroy()
    #initialize the login interface and wait for successful authentication.
        show_login(root, handle_login)

    #this stores the authenticated user's name and open the main application
    def handle_login(user):
        root.current_user_name = user["full_name"]
        run_app(root)
    root.logout = logout
    root.current_user_name = getattr(
        root,
        "current_user_name",
        "Administrator" )

    #defining the color palette as variable and assigning color values to it 
    DARK_GREEN = "#04574F"
    LIGHT_GREEN = "#159D8C"
    WHITE = "#FFFFFF"
    BACKGROUND = "#F3F6F5"
    DARK_TEXT = "#263238"
    GRAY = "#77817F"

    #configuring the appearance mode and default color
    ctk.set_appearance_mode("light")
    ctk.set_default_color_theme("green")

    app = root
    app.title("PharmaCare - Pharmacy Management System")
    app.geometry("1200x750")
    app.minsize(1000, 600)
    app.configure(
        fg_color=BACKGROUND )

    #calling the database table creation function to ensure the necessary table creation
    create_table()
    
    # SIDEBAR
    sidebar = ctk.CTkFrame(
        app,
        width=220,
        fg_color=DARK_GREEN,
        corner_radius=0 )
    sidebar.pack(
        side="left",
        fill="y" )
    sidebar.pack_propagate(False)

    #displaying the aplication name at the top of the slidebar
    logo = ctk.CTkLabel(
        sidebar,
        text="PharmaCare",
        font=("Segoe UI", 34, "bold"),
        text_color=WHITE )
    logo.pack(
        pady=(35, 8) )

    #display the pharmacy management subtitle below the applicarion logo
    subtitle = ctk.CTkLabel(
        sidebar,
        text="PHARMACY MANAGEMENT",
        font=("Segoe UI", 14, "bold"),
        text_color="#B2DFDB" )
    subtitle.pack(
        pady=(0, 35) )

    #creating the main area that holds the navigation bar and application pages
    main_area = ctk.CTkFrame(
        app,
        fg_color=BACKGROUND,
        corner_radius=0 )
    main_area.pack(
        side="right",
        fill="both",
        expand=True )

    #creating the top navigation bar
    topbar = ctk.CTkFrame(
        main_area,
        height=70,
        fg_color=WHITE,
        corner_radius=0 )
    topbar.pack( fill="x")
    topbar.pack_propagate(False)

    #displaying the title of the currently selected application page
    topbar_title = ctk.CTkLabel(
        topbar, 
        text="Dashboard",
        font=("Segoe UI", 25, "bold"),
        text_color=DARK_GREEN)
    topbar_title.pack(
        side="left",
        padx=30 )

    #displaying the current date in the top navigation bar
    
    current_date = datetime.now().strftime( "%B %d, %Y") + " GC"
    date_label = ctk.CTkLabel(
        topbar,
        text=current_date,
        font=("Segoe UI", 18, "bold"),
        text_color=DARK_GREEN )
    date_label.pack(
        side="right",
        padx=30 )

    #displaying the name of the users currently authenticated
    user_label = ctk.CTkLabel(
        topbar,
        text=f"Signed in: {root.current_user_name}",
        font=("Segoe UI", 12, "bold"),
        text_color=GRAY )
    user_label.pack(
        side="right",
        padx=15 )

    #creating a signed out button that ends the current session and returns to login
    logout_button = ctk.CTkButton(
        topbar,
        text="Sign out",
        width=90,
        height=34,
        fg_color="#E8F5F1",
        hover_color="#CDE9DF",
        text_color=DARK_GREEN,
        font=("Segoe UI", 12, "bold"),
        command=root.logout )
    logout_button.pack(
        side="right",
        padx=12 )

    #create a container where the selected module will be displayed
    page_container = ctk.CTkFrame(
        main_area,
        fg_color=BACKGROUND,
        corner_radius=0 )
    page_container.pack(
        fill="both",
        expand=True )

    #defining the function that is responsible for switching between the application modules
    current_page = None

    def show_page(page_name):
        nonlocal current_page
        topbar_title.configure(
            text=page_name )

        #clearing the previous page widgets before displaying the newely selected module
        for widget in page_container.winfo_children():
            widget.destroy()

        #identifying the selected page and loads its correspoinding interface
        if page_name == "Dashboard":
            current_page = create_dashboard_page(
                page_container )
        elif page_name == "Medicines":
            current_page = create_medicine_page(
                page_container )
        elif page_name == "Sales":
            current_page = create_sales_page(
                page_container )
        elif page_name == "Suppliers":
            current_page = create_supplier_page(
                page_container )
        elif page_name == "Reports":
            current_page = create_reports_page(
                page_container )

    #creating navigation buttons and also adding icons
    menu_items = [
        ("▦", "Dashboard"),
        ("💊", "Medicines"),
        ("🛒", "Sales"),
        ("🚚", "Suppliers"),
        ("📊", "Reports")
    ]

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
            command=lambda name=item: show_page(name) )
        menu_button.pack(
            fill="x",
            padx=12,
            pady=5 )

    #providing an exit button that closes the application completely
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
        command=app.destroy )
    exit_button.pack(
        side="bottom",
        fill="x",
        padx=12,
        pady=25 )

    #applying function calling so it loads the dashboard automatically afeter successful authenticton
    show_page("Dashboard")

#starts the application by the login interface before granting dashboard access
if __name__ == "__main__":
    from login_ui import show_login
    ctk.set_appearance_mode("light")
    ctk.set_default_color_theme("green")
    app = ctk.CTk()
    def handle_login(user):
        app.current_user_name = user["full_name"]
        run_app(app)
    show_login( app, handle_login)
#start CustomTkinter's event loop to handle user interactions
    app.mainloop()
