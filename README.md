# 💊 PharmaCare – Pharmacy Management System

A desktop-based Pharmacy Management System developed using **Python, CustomTkinter, and SQLite**. PharmaCare provides an organized and user-friendly platform for managing medicines, suppliers, sales transactions, inventory, pharmacy reports, and secure user authentication.

## 📖 Project Overview

PharmaCare is a desktop application designed to simplify and organize daily pharmacy operations.

Managing pharmacy activities manually can be time-consuming and may lead to difficulties in tracking medicine stock, supplier information, sales transactions, and expiry dates.

PharmaCare provides a centralized platform where pharmacy users can manage these activities efficiently through a graphical user interface built with CustomTkinter and a SQLite database for storing and managing application data.

The system also includes a login and account recovery mechanism to provide controlled access to the pharmacy application.

The application is designed with simplicity, usability, security, and organized data management in mind.

## 🎯 Project Objectives

The main objectives of this project are:

- To simplify medicine and inventory management.
- To maintain accurate medicine records.
- To organize supplier information.
- To process and record medicine sales.
- To monitor available stock and medicine expiry dates.
- To generate useful pharmacy reports.
- To reduce manual record-keeping activities.
- To provide secure user authentication.
- To implement email-based password recovery.
- To develop a user-friendly desktop application.

## ✨ Key Features

### 1. User Authentication and Account Management

- Provides a secure login interface for registered users.
- Allows the initial administrator account to be created during first-time setup.
- Authenticates users using their registered email and password.
- Provides a show/hide password option.
- Includes a forgot-password feature.
- Sends a six-digit verification code to the registered email address.
- Allows users to create a new password after successful email verification.
- Provides a sign-out option to return to the login screen.
- Stores passwords using salted PBKDF2-SHA256 hashing.

### 2. Dashboard

- Provides an overview of pharmacy activities.
- Displays important pharmacy statistics.
- Presents key information in organized dashboard cards.
- Helps users monitor the general status of pharmacy operations.

### 3. Medicine Management

- Register new medicines.
- View all registered medicines.
- Search medicines by ID or name.
- Update existing medicine information.
- Delete medicine records.
- Manage medicine quantities, prices, batches, and expiry dates.

### 4. Supplier Management

- Register new suppliers.
- View supplier records.
- Search suppliers by ID or name.
- Update supplier information.
- Delete supplier records.
- Maintain organized supplier information.

### 5. Sales Management

- Process medicine sales.
- Validate medicine availability before completing a sale.
- Calculate the total sales price automatically.
- Update medicine stock after successful transactions.
- Maintain sales transaction records.
- View sales history.

### 6. Reports Management

- View total registered medicines.
- Monitor available stock.
- View total sales revenue.
- Monitor registered suppliers.
- Identify low-stock medicines.
- Check expired and soon-to-expire medicines.
- View recent sales history.
- Refresh report information.

## 🛠️ Technologies Used

| Technology | Purpose |
|---|---|
| Python | Main programming language |
| CustomTkinter | Modern graphical user interface |
| Tkinter | Desktop interface components |
| ttk | Tables and Treeview components |
| SQLite | Database management |
| hashlib | Password hashing and verification code hashing |
| smtplib | Sending password recovery emails |
| Git | Version control |
| GitHub | Source code hosting and collaboration |
| Visual Studio Code | Development environment |

## 📂 Project Structure

The project is organized into separate files and modules to make the application easier to understand, maintain, and update.

```text
Pharmacy_Management_System/
│
├── main.py
│
├── database.py
├── medicine.py
├── supplier.py
├── sales.py
│
├── dashboard.py
├── medicine_page.py
├── supplier_page.py
├── sales_page.py
├── reports_page.py
│
├── auth.py
├── login_ui.py
├── mailer.py
├── email_config.py
│
├── requirements.txt
├── .gitignore
├── README.md
│
└── pharmacy.db
```

### Description of Important Files

| File | Responsibility |
|---|---|
| `main.py` | Starts the application, handles login integration, and manages navigation between modules. |
| `database.py` | Handles database connections and table creation. |
| `medicine.py` | Handles medicine database operations. |
| `supplier.py` | Handles supplier database operations. |
| `sales.py` | Processes sales and retrieves sales records. |
| `dashboard.py` | Displays pharmacy dashboard information. |
| `medicine_page.py` | Provides the medicine management interface. |
| `supplier_page.py` | Provides the supplier management interface. |
| `sales_page.py` | Provides the sales management interface. |
| `reports_page.py` | Displays pharmacy reports and statistics. |
| `auth.py` | Handles account registration, login authentication, password hashing, and password recovery. |
| `login_ui.py` | Provides the login, administrator registration, email verification, and password reset interfaces. |
| `mailer.py` | Sends password recovery verification codes through Gmail SMTP. |
| `email_config.py` | Stores the Gmail sender configuration required for email verification. |
| `requirements.txt` | Contains the external Python dependencies required by the application. |
| `pharmacy.db` | SQLite database used to store pharmacy and authentication records. |

## 💻 System Requirements

To run this application, you need:

- Windows, Linux, or macOS.
- Python 3.
- Visual Studio Code or another Python IDE.
- CustomTkinter library.
- An internet connection for email-based password recovery.
- A Gmail account with a configured Google App Password for sending verification emails.

SQLite is included in Python's standard library, so a separate SQLite installation is generally not required.

## ⚙️ Installation and Setup

Follow these steps to set up PharmaCare on your computer.

### Step 1: Clone the Repository

Open your terminal and run:

```bash
git clone https://github.com/Kebron-Getnet/Pharmacy_Management_System.git
```

### Step 2: Navigate to the Project Folder

```bash
cd Pharmacy_Management_System
```

### Step 3: Create a Virtual Environment (Recommended)

```bash
python -m venv .venv
```

Activate the virtual environment on Windows:

```powershell
.venv\Scripts\activate
```

### Step 4: Install Required Dependencies

Run:

```bash
python -m pip install -r requirements.txt
```

### Step 5: Configure Email Verification

To enable the forgot-password feature, configure your Gmail account.

1. Open your Google Account.
2. Enable 2-Step Verification if it is not already enabled.
3. Visit [Google App Passwords](https://myaccount.google.com/apppasswords).
4. Generate an App Password.
5. Open `email_config.py` in your project.
6. Enter your Gmail address and generated App Password.

Example:

```python
EMAIL_ADDRESS = "yourpharmacareemail@gmail.com"

EMAIL_APP_PASSWORD = "your_google_app_password"

SMTP_SERVER = "smtp.gmail.com"

SMTP_PORT = 587
```

**Important:** Use a Google App Password instead of your normal Gmail password. Never upload your actual email credentials to GitHub. Keep `email_config.py` excluded through `.gitignore`.

### Step 6: Open the Project

Open the project folder in Visual Studio Code.

```bash
code .
```

## ▶️ How to Run the Application

After completing the installation and configuration:

1. Open the project in Visual Studio Code.
2. Open the integrated terminal.
3. Activate your virtual environment.
4. Make sure you are in the main project directory.
5. Run the application:

```bash
python main.py
```

### First-Time Application Setup

When the application is launched for the first time:

1. The administrator registration page appears if no user account exists.
2. Enter your full name, registered email address, and password.
3. Confirm your password and create the administrator account.
4. Return to the login page.
5. Sign in using your registered email and password.
6. Access the PharmaCare dashboard.

### Password Recovery Process

If a user forgets their password:

1. Open the login page.
2. Select **Forgot your password?**
3. Enter the registered email address.
4. Receive the six-digit verification code through email.
5. Enter the verification code.
6. Create and confirm a new password.
7. Return to the login page and sign in using the new password.

The verification code expires after 10 minutes, and five unsuccessful verification attempts invalidate the code.

## 🧩 Application Modules

The application is divided into different modules, each responsible for a specific pharmacy operation.

### Authentication Module

Controls access to the application through account registration, login authentication, and email-based password recovery.

### Dashboard Module

Provides an overview of important pharmacy information and activities.

### Medicine Module

Manages medicine registration, searching, updating, deletion, and stock information.

### Supplier Module

Manages supplier records and maintains supplier information.

### Sales Module

Handles medicine sales, calculates transaction totals, checks available stock, and records completed transactions.

### Reports Module

Provides information about medicine stock, sales revenue, suppliers, low-stock medicines, and expiry notifications.

## 🗄️ Database Management

The application uses **SQLite** as its database management system.

SQLite provides a lightweight way to store and retrieve pharmacy information without requiring a separate database server.

The database is responsible for storing information such as:

- Medicine details.
- Supplier information.
- Sales transactions.
- Medicine quantities and prices.
- Batch numbers and expiry dates.
- Registered user account information.
- Password hashes and salts.
- Password recovery verification information.

The application uses Python's `sqlite3` module to communicate with the database.

## 🔐 Security Features

PharmaCare incorporates several security measures:

- Passwords are stored as salted PBKDF2-SHA256 hashes rather than plain text.
- Verification codes are hashed before being stored in the database.
- Verification codes have a limited validity period.
- Incorrect verification attempts are restricted.
- Email credentials are maintained separately from the main application code.
- Login authentication is required before accessing the main dashboard.

## 🧪 Testing

The system can be tested by checking the main operations of each module.

| Module | Testing Activities |
|---|---|
| Authentication | Test administrator registration, login, incorrect credentials, and sign-out. |
| Password Recovery | Test email delivery, verification code validation, expiration, and password updating. |
| Medicine | Test registration, searching, updating, and deletion. |
| Supplier | Test supplier registration, searching, updating, and deletion. |
| Sales | Test transactions, stock validation, and sales history. |
| Dashboard | Verify displayed pharmacy statistics. |
| Reports | Verify stock information, sales revenue, and expiry notifications. |
| Database | Verify that records are correctly saved and retrieved. |

## 🚀 Future Improvements

The following features may be considered for future versions:

- Role-based access for administrators and pharmacy staff.
- Medicine barcode scanning.
- Invoice generation and printing.
- Advanced sales reports.
- Data backup and restoration.
- Improved search and filtering options.
- Export reports to PDF and Excel.
- Improved dashboard analytics.
- Additional account management features.

## 🤝 Contributing

Contributions and suggestions are welcome.

If you would like to improve this project:

1. Fork the repository.
2. Create a new branch.
3. Make your changes.
4. Commit your changes with a meaningful commit message.
5. Submit a Pull Request.

## 📄 License

No license has currently been specified for this project. Please contact the repository owner before reusing or distributing the source code.

## 🙏 Acknowledgements

This project was developed as a practical learning project to strengthen knowledge of:

- Python programming.
- Graphical user interface development.
- Database management using SQLite.
- User authentication and password security.
- Email integration.
- Software development practices.
- Git and GitHub version control.

Thank you for visiting the **PharmaCare – Pharmacy Management System** repository!

---

## 👥 Group Members

The following students contributed to the development of the PharmaCare Pharmacy Management System.

| No. | Full Name | Student ID |
|---:|---|---|
| 1 | Hayat Fedlu | NSR/0835/18 |
| 2 | Nejat Fedilu | NSR/1862/18 |
| 3 | Fyori Shmels | NSR/0730/18 |
| 4 | Lidia Jemal | NSR/1022/18 |
| 5 | Kebron Getnet | NSR/0960/18 |

**Project: PharmaCare – Pharmacy Management System**
