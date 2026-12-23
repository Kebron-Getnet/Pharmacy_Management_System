
import customtkinter as ctk
from tkinter import messagebox

from auth import (
    create_auth_tables,
    user_count,
    create_first_user,
    authenticate,
    issue_reset_code,
    verify_reset_code,
    update_password
)

from mailer import send_verification_email


#section: authentication interface color palette

# define the colors used throughout the pharm acare authentication interface.
DARK_GREEN = "#04574F"
DEEP_GREEN = "#023B36"
ACCENT = "#159D8C"
PALE_GREEN = "#E8F5F1"
BACKGROUND = "#F3F7F5"
WHITE = "#FFFFFF"
TEXT = "#20312E"
MUTED = "#71817D"
BORDER = "#DCE8E3"


#section: main authentication window

class PharmaCareLogin:

    def __init__(self, root, on_login):
        """initialize the authentication window and prepare its interface."""

        self.root = root
        self.on_login = on_login

        # initialize the email addresses used during password recovery.
        self.reset_email = ""
        self.verified_email = ""

        # configure the main application window.
        create_auth_tables()

        root.title("PharmaCare | Secure Sign In")
        root.geometry("1050x680")
        root.minsize(900, 620)
        root.configure(fg_color=BACKGROUND)

        # create the main container for the branding and login panels.
        self.shell = ctk.CTkFrame(
            root,
            fg_color=WHITE,
            corner_radius=22,
            border_width=1,
            border_color=BORDER
        )

        self.shell.pack(
            fill="both",
            expand=True,
            padx=35,
            pady=30
        )

        # configure equal-height columns with balanced panel proportions.
        self.shell.grid_columnconfigure(
            0, weight=11, uniform="login"
        )

        self.shell.grid_columnconfigure(
            1, weight=10, uniform="login"
        )

        self.shell.grid_rowconfigure(0, weight=1)

        # create the left-side branding and application information panel.
        self.brand_panel = ctk.CTkFrame(
            self.shell,
            fg_color=DARK_GREEN,
            corner_radius=18
        )

        self.brand_panel.grid(
            row=0,
            column=0,
            sticky="nsew",
            padx=(10, 5),
            pady=10
        )

        self._build_brand_panel()

        # create the right-side panel for login and recovery forms.
        self.form_panel = ctk.CTkFrame(
            self.shell,
            fg_color=WHITE,
            corner_radius=18
        )

        self.form_panel.grid(
            row=0,
            column=1,
            sticky="nsew",
            padx=(5, 10),
            pady=10
        )

        self.form_panel.grid_columnconfigure(
            0, weight=1
        )

        # display the login form when the authentication window opens.
        self.show_login()

    #section: branding panel design

    def _build_brand_panel(self):
        """build the left panel containing the PharmaCare branding and features."""

        p = self.brand_panel

        # display the pharmacy symbol above the application name.
        ctk.CTkLabel(
            p,
            text="✚",
            font=("Segoe UI", 46, "bold"),
            text_color=WHITE
        ).pack(
            anchor="w",
            padx=38,
            pady=(45, 0)
        )

        # display the main PharmaCare application name.
        ctk.CTkLabel(
            p,
            text="PharmaCare",
            font=("Segoe UI", 34, "bold"),
            text_color=WHITE
        ).pack(
            anchor="w",
            padx=38,
            pady=(5, 0)
        )

        # identify the application as a pharmacy management system.
        ctk.CTkLabel(
            p,
            text="PHARMACY MANAGEMENT SYSTEM",
            font=("Segoe UI", 11, "bold"),
            text_color="#BDE6DB"
        ).pack(
            anchor="w",
            padx=40,
            pady=(2, 30)
        )

        # add a decorative accent line beneath the application subtitle.
        ctk.CTkFrame(
            p,
            height=3,
            width=65,
            fg_color="#62C7AE",
            corner_radius=4
        ).pack(
            anchor="w",
            padx=40,
            pady=(0, 25)
        )

        # display the main introductory message of the application.
        ctk.CTkLabel(
            p,
            text="Care that is\norganized.\nInventory that is\nunder control.",
            font=("Segoe UI", 25, "bold"),
            text_color=WHITE,
            justify="left",
            wraplength=340
        ).pack(
            anchor="w",
            padx=40,
            pady=(0, 18)
        )

        # briefly describe the main purpose of the pharmacy management system.
        ctk.CTkLabel(
            p,
            text=(
                "A secure workspace for managing medicines, "
                "stock, suppliers and daily pharmacy sales."
            ),
            font=("Segoe UI", 13),
            text_color="#D0E7E0",
            justify="left",
            wraplength=330
        ).pack(
            anchor="w",
            padx=40
        )

        # define the key features displayed in the branding panel.
        features = [
            ("✓", "Medicine & inventory management"),
            ("✓", "Sales and supplier records"),
            ("✓", "Reports and expiry monitoring"),
            ("✓", "Protected account access"),
        ]

        # display each application feature with a checkmark.
        for symbol, label in features:

            line = ctk.CTkFrame(
                p,
                fg_color="transparent"
            )

            line.pack(
                anchor="w",
                padx=40,
                pady=(
                    25 if label.startswith("Medicine") else 8,
                    0
                )
            )

            ctk.CTkLabel(
                line,
                text=symbol,
                text_color="#7CE0C2",
                font=("Segoe UI", 16, "bold")
            ).pack(
                side="left",
                padx=(0, 12)
            )

            ctk.CTkLabel(
                line,
                text=label,
                text_color=WHITE,
                font=("Segoe UI", 12)
            ).pack(side="left")

        # display the security branding at the bottom of the panel.
        ctk.CTkLabel(
            p,
            text="PHARMAcare  •  SECURE ACCESS",
            text_color="#A9D3C8",
            font=("Segoe UI", 9, "bold")
        ).pack(
            side="bottom",
            anchor="w",
            padx=40,
            pady=28
        )

    #section: reusable form components

    def _clear_form(self):
        """remove existing form widgets before displaying another authentication page."""

        for widget in self.form_panel.winfo_children():
            widget.destroy()

    def _heading(self, eyebrow, title, subtitle):
        """display a consistent heading and description for each authentication page."""

        # display the small section label above the main heading.
        ctk.CTkLabel(
            self.form_panel,
            text=eyebrow.upper(),
            text_color=ACCENT,
            font=("Segoe UI", 10, "bold")
        ).pack(
            anchor="w",
            padx=42,
            pady=(48, 8)
        )

        # display the main title of the current authentication page.
        ctk.CTkLabel(
            self.form_panel,
            text=title,
            text_color=DEEP_GREEN,
            font=("Segoe UI", 28, "bold")
        ).pack(
            anchor="w",
            padx=42
        )

        # display additional instructions below the page title.
        ctk.CTkLabel(
            self.form_panel,
            text=subtitle,
            text_color=MUTED,
            font=("Segoe UI", 12),
            wraplength=390,
            justify="left"
        ).pack(
            anchor="w",
            padx=42,
            pady=(7, 25)
        )

    def _entry(self, placeholder, show=None):
        """create a consistently styled input field for authentication forms."""

        entry = ctk.CTkEntry(
            self.form_panel,
            height=45,
            corner_radius=10,
            border_color=BORDER,
            fg_color="#FBFDFC",
            text_color=TEXT,
            placeholder_text=placeholder,
            placeholder_text_color="#98A6A1",
            show=show,
            font=("Segoe UI", 13)
        )

        entry.pack(
            fill="x",
            padx=42,
            pady=7
        )

        return entry

    def _button(self, text, command):
        """create a reusable primary action button for authentication forms."""

        ctk.CTkButton(
            self.form_panel,
            text=text,
            command=command,
            height=46,
            corner_radius=10,
            fg_color=DARK_GREEN,
            hover_color=ACCENT,
            text_color=WHITE,
            font=("Segoe UI", 14, "bold")
        ).pack(
            fill="x",
            padx=42,
            pady=(18, 8)
        )

    def _link(self, text, command):
        """create a secondary navigation button for switching authentication pages."""

        ctk.CTkButton(
            self.form_panel,
            text=text,
            command=command,
            fg_color="transparent",
            hover_color=PALE_GREEN,
            text_color=ACCENT,
            height=30,
            font=("Segoe UI", 12, "bold")
        ).pack(pady=(5, 0))

    #section: user login interface

    def show_login(self):
        """display the login form for existing PharmaCare users."""

        self._clear_form()

        self._heading(
            "Welcome back",
            "Sign in to PharmaCare",
            "Enter your account details to continue to your pharmacy workspace."
        )

        # create the email and password input fields.
        self.email_entry = self._entry(
            "Email address"
        )

        self.password_entry = self._entry(
            "Password",
            show="•"
        )

        # initialize the variable controlling password visibility.
        self.show_password_var = ctk.BooleanVar(
            value=False
        )

        # provide an option to show or hide the entered password.
        ctk.CTkCheckBox(
            self.form_panel,
            text="Show password",
            variable=self.show_password_var,
            command=self._toggle_login_password,
            text_color=MUTED,
            fg_color=ACCENT,
            hover_color=DARK_GREEN,
            font=("Segoe UI", 11)
        ).pack(
            anchor="w",
            padx=44,
            pady=(6, 0)
        )

        # submit the entered credentials for authentication.
        self._button(
            "Sign in  →",
            self._login
        )

        # provide access to the password recovery process.
        self._link(
            "Forgot your password?",
            self.show_forgot
        )

        # display a short security reminder at the bottom of the login form.
        ctk.CTkLabel(
            self.form_panel,
            text="Your pharmacy data stays in your local database.",
            text_color=MUTED,
            font=("Segoe UI", 10)
        ).pack(
            side="bottom",
            pady=25
        )

    def _toggle_login_password(self):
        """toggle the visibility of the password entered on the login form."""

        if self.show_password_var.get():
            self.password_entry.configure(show="")
        else:
            self.password_entry.configure(show="•")

    #section: first administrator registration

    def show_first_admin(self):
        """display the initial administrator registration form when no user exists."""

        self._clear_form()

        self._heading(
            "First-time setup",
            "Create administrator",
            "No user account exists yet. Create the first administrator account to protect this pharmacy system."
        )

        # create the account registration input fields.
        self.name_entry = self._entry(
            "Full name"
        )

        self.email_entry = self._entry(
            "Email address"
        )

        self.password_entry = self._entry(
            "Create password (at least 8 characters)",
            show="•"
        )

        self.confirm_entry = self._entry(
            "Confirm password",
            show="•"
        )

        # submit the administrator registration information.
        self._button(
            "Create administrator account",
            self._create_admin
        )

        # remind the administrator to use an accessible recovery email address.
        ctk.CTkLabel(
            self.form_panel,
            text="Use an email address you can access for password recovery.",
            text_color=MUTED,
            font=("Segoe UI", 10),
            wraplength=360
        ).pack(
            padx=42,
            pady=8
        )

    def _create_admin(self):
        """validate the registration details and create the first administrator account."""

        name = self.name_entry.get().strip()
        email = self.email_entry.get().strip()

        password = self.password_entry.get()
        confirm = self.confirm_entry.get()

        # ensure that both password fields contain the same value.
        if password != confirm:

            messagebox.showwarning(
                "Password mismatch",
                "The two passwords do not match.",
                parent=self.root
            )

            return

        # create the administrator account using the authentication module.
        ok, msg = create_first_user(
            name,
            email,
            password
        )

        if ok:

            messagebox.showinfo(
                "Account created",
                "Administrator account created. Please sign in.",
                parent=self.root
            )

            # return to the login page after successful registration.
            self.show_login()

            # automatically fill in the registered email address.
            self.email_entry.insert(0, email)

        else:

            messagebox.showerror(
                "Cannot create account",
                msg,
                parent=self.root
            )

    #section: user login authentication

    def _login(self):
        """validate the submitted credentials and open the main application after successful login."""

        email = self.email_entry.get().strip()
        password = self.password_entry.get()

        # ensure that both login fields contain information.
        if not email or not password:

            messagebox.showwarning(
                "Missing details",
                "Enter your email and password.",
                parent=self.root
            )

            return

        # verify the submitted credentials against the stored user account.
        user = authenticate(
            email,
            password
        )

        # reject the login attempt if the credentials are incorrect.
        if not user:

            messagebox.showerror(
                "Sign-in failed",
                "Email or password is incorrect.",
                parent=self.root
            )

            return

        # pass the authenticated user's information to the main application.
        self.on_login(user)

    #section: forgot password interface

    def show_forgot(self):
        """display the password recovery form and request the registered email address."""

        self._clear_form()

        self._heading(
            "Account recovery",
            "Forgot password?",
            "Enter the email address registered to your PharmaCare account. We will send a one-time verification code."
        )

        # create the input field for the registered email address.
        self.reset_email_entry = self._entry(
            "Registered email address"
        )

        # initiate the email verification process.
        self._button(
            "Send verification code",
            self._send_code
        )

        # provide navigation back to the login page.
        self._link(
            "← Back to sign in",
            self.show_login
        )

    def _send_code(self):
        """generate a recovery code and send it to the submitted email address."""

        email = self.reset_email_entry.get().strip().lower()

        # validate the email format before requesting a recovery code.
        if not email or "@" not in email:

            messagebox.showwarning(
                "Invalid email",
                "Enter a valid email address.",
                parent=self.root
            )

            return

        try:

            # generate and store a password recovery code.
            _, code = issue_reset_code(email)

            # send the generated code only when the email belongs to a registered user.
            if code is not None:

                send_verification_email(
                    email,
                    code
                )

            self.reset_email = email

            # display a neutral message to avoid revealing whether an email is registered.
            messagebox.showinfo(
                "Check your email",
                "If this address is registered, a verification code has been sent. "
                "The code expires in 10 minutes.",
                parent=self.root
            )

            # open the verification page after submitting the email address.
            self.show_verify_code()

        except Exception as error:

            # display an error if the email verification message cannot be sent.
            messagebox.showerror(
                "Email could not be sent",
                str(error),
                parent=self.root
            )

    #section: email verification interface

    def show_verify_code(self):
        """display the form where users enter their email verification code."""

        self._clear_form()

        self._heading(
            "Email verification",
            "Enter verification code",
            f"If {self.reset_email} is registered, a six-digit code has been sent. It is valid for 10 minutes."
        )

        # create the input field for the six-digit verification code.
        self.otp_entry = self._entry(
            "6-digit verification code"
        )

        # submit the code for verification.
        self._button(
            "Verify code",
            self._verify_code
        )

        # allow the user to request another verification code.
        self._link(
            "Send a new code",
            self.show_forgot
        )

        # provide navigation back to the login page.
        self._link(
            "← Back to sign in",
            self.show_login
        )

    def _verify_code(self):
        """verify the submitted recovery code before allowing password replacement."""

        # validate the entered code against the stored recovery information.
        ok, message = verify_reset_code(
            self.reset_email,
            self.otp_entry.get()
        )

        # keep the user on the verification page if the code is invalid.
        if not ok:

            messagebox.showerror(
                "Verification failed",
                message,
                parent=self.root
            )

            return

        # retain the verified email address for the password update process.
        self.verified_email = self.reset_email

        # display the new password form after successful verification.
        self.show_new_password()

    #section new password interface

    def show_new_password(self):
        """display the form for entering and confirming a replacement password."""

        self._clear_form()

        self._heading(
            "Almost done",
            "Create a new password",
            "Choose a strong password with at least 8 characters."
        )

        # create the new password and confirmation input fields.
        self.new_password_entry = self._entry(
            "New password",
            show="•"
        )

        self.confirm_password_entry = self._entry(
            "Confirm new password",
            show="•"
        )

        # submit the new password for validation and updating.
        self._button(
            "Update password",
            self._save_new_password
        )

    def _save_new_password(self):
        """validate the new password and save it to the verified user account."""

        password = self.new_password_entry.get()
        confirm = self.confirm_password_entry.get()

        # ensure that both password fields contain the same value.
        if password != confirm:

            messagebox.showwarning(
                "Password mismatch",
                "The passwords do not match.",
                parent=self.root
            )

            return

        # update the account password through the authentication module.
        ok, message = update_password(
            self.verified_email,
            password
        )

        if ok:

            messagebox.showinfo(
                "Password updated",
                message,
                parent=self.root
            )

            # return to the login page after successfully changing the password.
            self.show_login()

            # automatically fill in the email address of the updated account.
            self.email_entry.insert(
                0,
                self.verified_email
            )

        else:

            messagebox.showerror(
                "Could not update password",
                message,
                parent=self.root
            )


#section authentication window initialization

def show_login(root, on_login):
    """initialize the login interface and connect it to the main application."""

    # create the authentication window and its interface components.
    screen = PharmaCareLogin(
        root,
        on_login
    )
    # display administrator registration when no user account exists.
    if user_count() == 0:

        screen.show_first_admin()

    return screen
