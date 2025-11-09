import sqlite3
import random
import re

def send_otp(mobile):
    otp = str(random.randint(1000, 9999))
    print(f"OTP sent to {mobile}: {otp}")
    return otp

def is_valid_password(password):
    return (
        len(password) >= 6 and
        re.search(r"[A-Z]", password) and
        re.search(r"[a-z]", password) and
        re.search(r"[0-9]", password) and
        re.search(r"[!@#$%^&*(),.?\":{}|<>]", password)
    )

def is_valid_mobile(mobile):
    return re.fullmatch(r"[6-9]\d{9}", mobile) is not None

def is_valid_email(email):
    return re.fullmatch(r"[^@]+@[^@]+\.[^@]+", email) is not None

def register():
    try:
        username = input("Enter username: ")

        # Password validation loop
        while True:
            password = input("Enter password: ")
            if len(password) < 6 or not re.search(r"[A-Z]", password) or not re.search(r"[a-z]", password) or not re.search(r"[0-9]", password) or not re.search(r"[!@#$%^&*(),.?\":{}|<>]", password):
                print("Password must be at least 6 characters and include uppercase, lowercase, digit, and special character.")
            else:
                break

        # Email validation loop
        while True:
            email = input("Enter email: ")
            if not re.fullmatch(r"[^@]+@(gmail|yahoo|outlook)\.com", email):
                print("Only Gmail, Yahoo, or Outlook emails are allowed in lower case (e.g., ankit@gmail.com).")
            else:
                break

        # Mobile validation loop
        while True:
            mobile = input("Enter mobile number: ")
            if not re.fullmatch(r"[6-9]\d{9}", mobile):
                print("Mobile number must be 10 digits starting with 6-9.")
            else:
                break

        # OTP verification
        otp = send_otp(mobile)
        user_otp = input("Enter the OTP sent to your mobile: ")
        if user_otp != otp:
            print("Incorrect OTP.")
            return

        # Save to database
        conn = sqlite3.connect('grocery.db')
        cursor = conn.cursor()
        cursor.execute("INSERT INTO users (username, password, email, mobile, role) VALUES (?, ?, ?, ?, 'user')",
                       (username, password, email, mobile))
        conn.commit()
        conn.close()
        print("Registration successful!")

    except sqlite3.IntegrityError:
        print("Username already exists.")
    except Exception as e:
        print(f"Registration failed: {e}")

def login():
    try:
        username = input("Enter username: ")
        password = input("Enter password: ")

        conn = sqlite3.connect('grocery.db')
        cursor = conn.cursor()
        cursor.execute("SELECT username, role FROM users WHERE username=? AND password=?", (username, password))
        result = cursor.fetchone()
        conn.close()

        if result:
            print(f"Login successful! Welcome, {result[0]} (Role: {result[1]})")
            return result[0], result[1]
        else:
            print("Invalid credentials.")
            return None, None
    except Exception as e:
        print(f"Login error: {e}")
        return None, None