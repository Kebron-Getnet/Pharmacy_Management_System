
import smtplib
from email.message import EmailMessage

import email_config


#section: password recovery email service

def send_verification_email(recipient, code):
    """compose and securely send a password recovery email using gmail smtp."""

    # retrieve the configured sender email address and google app password.
    sender = email_config.EMAIL_ADDRESS.strip()

    app_password = (
        email_config.EMAIL_APP_PASSWORD
        .strip()
        .replace(" ", "")
    )

    # validate the email configuration before attempting to send a message.
    if (
        not sender
        or "@" not in sender
        or "paste_your_" in app_password
        or len(app_password) < 10
    ):
        raise RuntimeError(
            "Email is not configured. Open email_config.py "
            "and add your Gmail address and Google App Password."
        )

    # create the email message containing the password recovery instructions.
    message = EmailMessage()

    # define the email subject and sender information.
    message["Subject"] = (
        "PharmaCare Password Reset Verification"
    )

    message["From"] = f"PharmaCare Security <{sender}>"
    message["To"] = recipient

    # write the verification code and password recovery instructions in the email body.
    message.set_content(
        "Hello,\n\n"
        "You requested to reset your PharmaCare password.\n\n"
        f"Your verification code is: {code}\n\n"
        "This code expires in 10 minutes and can only be "
        "used once.\n\n"
        "If you did not request this reset, ignore this email.\n\n"
        "PharmaCare Security Team"
    )

    # establish a secure connection with the gmail smtp server.
    with smtplib.SMTP(
        email_config.SMTP_SERVER,
        email_config.SMTP_PORT,
        timeout=20
    ) as smtp:

        # initialize the smtp connection and enable tls encryption.
        smtp.ehlo()
        smtp.starttls()
        smtp.ehlo()

        # authenticate the sender using the configured google app password.
        smtp.login(sender, app_password)

        # deliver the verification email to the specified recipient.
        smtp.send_message(message)
