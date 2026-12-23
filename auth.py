import hashlib
import hmac
import secrets
import sqlite3
from datetime import datetime, timedelta

from database import connect_db

#section password security configuration

# define password hashing parameters and otp expiration time.
ITERATIONS = 310_000
OTP_MINUTES = 10


#section password hashing functions

def _hash_password(password, salt=None):
    """securely hash a password using pbkdf2-sha256 and a random salt."""

    salt = salt or secrets.token_bytes(16)

    digest = hashlib.pbkdf2_hmac(
        "sha256",
        password.encode("utf-8"),
        salt,
        ITERATIONS
    )

    return salt.hex(), digest.hex()


def _verify_password(password, salt_hex, expected_hex):
    """compare an entered password with its stored hash securely."""

    _, actual = _hash_password(
        password,
        bytes.fromhex(salt_hex)
    )

    return hmac.compare_digest(actual, expected_hex)


#section: authentication database management

def create_auth_tables():
    """create the database tables required for user accounts and password recovery."""

    connection = connect_db()
    cursor = connection.cursor()

    # create the users table to store registered account information.
    cursor.execute("""
        CREATE TABLE IF NOT EXISTS users (
            user_id INTEGER PRIMARY KEY AUTOINCREMENT,
            full_name TEXT NOT NULL,
            email TEXT NOT NULL UNIQUE COLLATE NOCASE,
            password_hash TEXT NOT NULL,
            password_salt TEXT NOT NULL,
            created_at TEXT NOT NULL
        )
    """)

    # create the password recovery table to store hashed otp codes and expiration times.
    cursor.execute("""
        CREATE TABLE IF NOT EXISTS password_resets (
            email TEXT PRIMARY KEY COLLATE NOCASE,
            otp_hash TEXT NOT NULL,
            expires_at TEXT NOT NULL,
            attempts INTEGER NOT NULL DEFAULT 0
        )
    """)

    connection.commit()
    connection.close()


def user_count():
    """return the total number of registered user accounts."""

    connection = connect_db()

    count = connection.execute(
        "SELECT COUNT(*) FROM users"
    ).fetchone()[0]

    connection.close()

    return count

#section administrator account registration

def create_first_user(full_name, email, password):
    """validate and register the first administrator account."""

    full_name = full_name.strip()
    email = email.strip().lower()

    # validate the required account information.
    if not full_name or not email or "@" not in email:
        return False, "Enter a valid name and email address."

    # enforce the minimum password length.
    if len(password) < 8:
        return False, "Password must contain at least 8 characters."

    # generate a unique salt and securely hash the password.
    salt, password_hash = _hash_password(password)

    connection = connect_db()

    try:
        connection.execute("""
            INSERT INTO users (
                full_name,
                email,
                password_hash,
                password_salt,
                created_at
            )
            VALUES (?, ?, ?, ?, ?)
        """, (
            full_name,
            email,
            password_hash,
            salt,
            datetime.now().isoformat(timespec="seconds")
        ))

        connection.commit()

        return True, "Administrator account created."

    except sqlite3.IntegrityError:
        return False, "An account with this email already exists."

    finally:
        connection.close()


#section: user login authentication

def authenticate(email, password):
    """verify login credentials and return the authenticated user's details."""

    connection = connect_db()

    # retrieve the account associated with the submitted email address.
    row = connection.execute("""
        SELECT
            user_id,
            full_name,
            email,
            password_hash,
            password_salt
        FROM users
        WHERE email = ? COLLATE NOCASE
    """, (email.strip(),)).fetchone()

    connection.close()

    # reject login attempts for unregistered email addresses.
    if not row:
        return None

    # verify the entered password against the stored password hash.
    if not _verify_password(password, row[4], row[3]):
        return None

    # return the authenticated user's account information.
    return {
        "user_id": row[0],
        "full_name": row[1],
        "email": row[2]
    }


#section: password recovery code generation

def issue_reset_code(email):
    """generate a six-digit otp and store its hashed value with an expiration time."""

    email = email.strip().lower()

    connection = connect_db()

    # check whether the submitted email belongs to a registered user.
    user = connection.execute(
        "SELECT user_id FROM users WHERE email = ? COLLATE NOCASE",
        (email,)
    ).fetchone()

    if not user:
        connection.close()
        return True, None

    # generate a cryptographically secure six-digit verification code.
    otp = f"{secrets.randbelow(1_000_000):06d}"

    # hash the verification code before storing it in the database.
    otp_hash = hashlib.sha256(
        otp.encode()
    ).hexdigest()

    # calculate the expiration time for the verification code.
    expires = (
        datetime.now() + timedelta(minutes=OTP_MINUTES)
    ).isoformat(timespec="seconds")

    # save the hashed code and reset the failed-attempt counter.
    connection.execute("""
        INSERT INTO password_resets (
            email,
            otp_hash,
            expires_at,
            attempts
        )
        VALUES (?, ?, ?, 0)

        ON CONFLICT(email) DO UPDATE SET
            otp_hash = excluded.otp_hash,
            expires_at = excluded.expires_at,
            attempts = 0
    """, (
        email,
        otp_hash,
        expires
    ))

    connection.commit()
    connection.close()

    return True, otp

#section: password recovery code verification

def verify_reset_code(email, otp):
    """validate the otp, check its expiration, and limit incorrect attempts."""

    email = email.strip().lower()

    connection = connect_db()

    # retrieve the stored verification information for the submitted email.
    row = connection.execute("""
        SELECT otp_hash, expires_at, attempts
        FROM password_resets
        WHERE email = ? COLLATE NOCASE
    """, (email,)).fetchone()

    if not row:
        connection.close()
        return False, "Request a new verification code."

    otp_hash, expires_at, attempts = row

    # reject the verification request after five unsuccessful attempts.
    if attempts >= 5:
        connection.execute(
            "DELETE FROM password_resets WHERE email = ?",
            (email,)
        )

        connection.commit()
        connection.close()

        return False, "Too many attempts. Request a new code."

    # check whether the verification code has expired.
    if datetime.now() > datetime.fromisoformat(expires_at):
        connection.execute(
            "DELETE FROM password_resets WHERE email = ?",
            (email,)
        )

        connection.commit()
        connection.close()

        return False, "The code has expired. Request a new one."

    # hash the entered code before comparing it with the stored hash.
    actual = hashlib.sha256(
        otp.strip().encode()
    ).hexdigest()

    #securely compare the submitted code with the stored verification hash.
    if not hmac.compare_digest(actual, otp_hash):
        connection.execute("""
            UPDATE password_resets
            SET attempts = attempts + 1
            WHERE email = ?
        """, (email,))

        connection.commit()
        connection.close()

        return False, "Incorrect verification code."

    connection.close()

    return True, "Email verified."


#section password update

def update_password(email, new_password):
    """replace the user's existing password with a securely hashed new password."""

    #enforce the minimum password length before updating the account.
    if len(new_password) < 8:
        return False, "Password must contain at least 8 characters."

    #generate a new salt and hash the replacement password.
    salt, password_hash = _hash_password(new_password)

    connection = connect_db()

    cursor = connection.cursor()

    # update the account with the newly generated password hash and salt.
    cursor.execute("""
        UPDATE users
        SET password_hash = ?,
            password_salt = ?
        WHERE email = ? COLLATE NOCASE
    """, (
        password_hash,
        salt,
        email.strip()
    ))

    if cursor.rowcount:
        #remove the recovery code after a successful password update.
        cursor.execute("""
            DELETE FROM password_resets
            WHERE email = ? COLLATE NOCASE
        """, (email.strip(),))
        connection.commit()
        connection.close()

        return True, "Password updated successfully."

    connection.close()

    return False, "Unable to update this account."
