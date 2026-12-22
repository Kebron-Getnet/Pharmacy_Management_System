# 💊 Pharmacy Management System

A desktop-based Pharmacy Management System developed using **Python, CustomTkinter, and SQLite**. The application provides a simple and user-friendly interface for managing medicines, suppliers, sales transactions, inventory, and pharmacy reports.

📖 Project Overview

The Pharmacy Management System is a desktop application designed to simplify and organize daily pharmacy operations.

Managing pharmacy activities manually can be time-consuming and may lead to difficulties in tracking medicine stock, supplier information, sales transactions, and expiry dates.

This system provides a centralized platform where pharmacy users can manage these activities efficiently. It uses a graphical user interface built with CustomTkinter and SQLite for storing and managing application data.

The application is designed with simplicity, usability, and organized data management in mind.

🎯 Project Objectives

The main objectives of this project are:

- To simplify medicine and inventory management.
- To maintain accurate medicine records.
- To organize supplier information.
- To process and record medicine sales.
- To monitor available stock and medicine expiry dates.
- To generate useful pharmacy reports.
- To reduce manual record-keeping activities.
- To provide a user-friendly desktop application.

 ✨ Key Features

 1. Dashboard
- Provides an overview of pharmacy activities.
- Displays important pharmacy statistics.
- Presents key information in organized dashboard cards.

 2. Medicine Management
- Register new medicines.
- View all registered medicines.
- Search medicines by ID or name.
- Update existing medicine information.
- Delete medicine records.
- Manage medicine quantities, prices, batches, and expiry dates.

 3. Supplier Management
- Register new suppliers.
- View supplier records.
- Search suppliers by ID or name.
- Update supplier information.
- Delete supplier records.
- Maintain organized supplier information.

 4. Sales Management
- Process medicine sales.
- Validate medicine availability before completing a sale.
- Calculate the total sales price automatically.
- Update medicine stock after successful transactions.
- Maintain sales transaction records.
- View sales history.

 5. Reports Management
- View total registered medicines.
- Monitor available stock.
- View total sales revenue.
- Monitor registered suppliers.
- Identify low-stock medicines.
- Check expired and soon-to-expire medicines.
- View recent sales history.
- Refresh report information.

🛠️ Technologies Used

 Technology                      Purpose 
Python...........................Main programming language 
CustomTkinter ....................Modern graphical user interface 
ttk..............................Tables and Treeview components 
SQLite.............................Database management 
Git.............................. Version control 
GitHub............................Source code hosting and collaboration 
Visual Studio Code.....................Development environment 

 📂 Project Structure

The project is organized into separate files and modules to make the application easier to understand, maintain, and update.

Pharmacy_Management_System/
│
├── main.py
│
├── database.py
│
├── medicine.py
│
├── supplier.py
│
├── sales.py
│
├── dashboard.py
│
├── medicine_page.py
│
├── supplier_page.py
│
├── sales_page.py
│
├── reports_page.py
│
├── README.md
│
└── pharmacy.db

Note:This is an illustrative structure based on the modules discussed in this project. Adjust the filenames and folders to match your actual GitHub repository.

 Description of Important Files

File                                Responsibility 
 main.py ........................... Starts the application and manages the main window and navigation. 
database.py........................... Handles database connections and table creation. 
medicine.py.........................Handles medicine database operations. 
supplier.py.........................Handles supplier database operations. 
sales.py.........................Processes sales and retrieves sales records. 
dashboard.py......................Displays pharmacy dashboard information. 
medicine_page.py.................Provides the medicine management interface. 
supplier_page.py................Provides the supplier management interface. 
sales_page.py...................Provides the sales management interface. 
reports_page.py....................Displays pharmacy reports and statistics. 

💻 System Requirements

To run this application, you need:

- Windows, Linux, or macOS.
- Python 3.
- Visual Studio Code or another Python IDE.
- CustomTkinter library.
- Basic knowledge of running Python applications.

SQLite is included in Python's standard library, so a separate SQLite installation is generally not required.

⚙️ Installation and Setup

Follow these steps to set up the project on your computer.

Step 1: Clone the Repository

Open your terminal and run:

bash
git clone YOUR_GITHUB_REPOSITORY_URL


Replace YOUR_GITHUB_REPOSITORY_URL with the actual URL of this repository.

Step 2: Navigate to the Project Folder

bash
cd Pharmacy_Management_System

Step 3: Install Required Dependencies

Install CustomTkinter:

bash
pip install customtkinter

Step 4: Open the Project

Open the project folder in Visual Studio Code.
bash
code .


▶️ How to Run the Application

After completing the installation:

1. Open the project in Visual Studio Code.
2. Open the integrated terminal.
3. Make sure you are in the main project directory.
4. Run the main application file:

bash
python main.py


Note:If your main application file has a different name, replace `main.py` with the correct filename.

🧩 Application Modules

The application is divided into several modules, each responsible for a specific pharmacy operation.

Dashboard Module

Provides an overview of the pharmacy's important information and activities.

Medicine Module

Manages medicine registration, searching, updating, deletion, and stock information.

Supplier Module

Manages supplier records and maintains supplier information.

Sales Module

Handles medicine sales, calculates transaction totals, checks available stock, and records completed transactions.

Reports Module

Provides information about medicine stock, sales revenue, suppliers, low-stock medicines, and expiry notifications.

🗄️ Database Management

The application uses SQLite as its database management system.

SQLite provides a lightweight way to store and retrieve pharmacy information without requiring a separate database server.

The database is responsible for storing information such as:

- Medicine details.
- Supplier information.
- Sales transactions.
- Medicine quantities and prices.
- Batch numbers and expiry dates.

The application uses Python's sqlite3 module to communicate with the database.

 🧪 Testing

The system can be tested by checking the main operations of each module.
               
Module                             Testing Activities 

Medicine...........................Test registration, searching, updating, and deletion. 
Supplier..............................Test supplier registration, searching, updating, and deletion. 
Sales..................................Test transactions, stock validation, and sales history. 
Dashboard..............................Verify displayed pharmacy statistics. 
Reports..................................Verify stock information, sales revenue, and expiry notifications. 
Database........................................Verify that records are correctly saved and retrieved. 

🚀 Future Improvements

The following features may be considered for future versions:

- User authentication and role-based access.
- Medicine barcode scanning.
- Invoice generation and printing.
- Advanced sales reports.
- Data backup and restoration.
- Improved search and filtering options.
- Export reports to PDF and Excel.
- Improved dashboard analytics.

🤝 Contributing

Contributions and suggestions are welcome.

If you would like to improve this project:

1. Fork the repository.
2. Create a new branch.
3. Make your changes.
4. Commit your changes with a meaningful commit message.
5. Submit a Pull Request.

📄 License

No license has currently been specified for this project. Please contact the repository owner before reusing or distributing the source code.

🙏 Acknowledgements

This project was developed as a practical learning project to strengthen knowledge of:

- Python programming.
- Graphical user interface development.
- Database management using SQLite.
- Software development practices.
- Git and GitHub version control.

Thank you for visiting the Pharmacy Management System repository!
:::
