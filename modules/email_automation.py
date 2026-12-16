
# SMARTTASK EMAIL AUTOMATION SYSTEM

import re
from email.message import EmailMessage


# 1. Validate email address

def validate_email(email):

    pattern = r"^[\w.+-]+@[\w-]+\.[\w.-]+$"

    return re.match(pattern, email) is not None


# 2. Create and preview email

def send_email():

    print("\n===== SMARTTASK EMAIL AUTOMATION =====")

    sender = input("Enter sender email: ")
    receiver = input("Enter receiver email: ")

    if not validate_email(sender):
        print("Invalid sender email address!")
        return

    if not validate_email(receiver):
        print("Invalid receiver email address!")
        return

    subject = input("Enter email subject: ")
    body = input("Enter email message: ")

    # Create email message
    msg = EmailMessage()

    msg["From"] = sender
    msg["To"] = receiver
    msg["Subject"] = subject

    msg.set_content(body)

    # Display email preview
    print("\n===== EMAIL PREVIEW =====")

    print(msg)

    # Simulate email sending
    print("\nSending email...")

    print("[SUCCESS] Demo email sent successfully!")

    print("Note: This is a simulation. No real email was sent.")


# 3. Main program

if __name__ == "__main__":

    send_email()
