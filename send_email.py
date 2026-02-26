import smtplib
import json
import os
from email.mime.text import MIMEText
from email.mime.multipart import MIMEMultipart

def create_email_message(sender_email, receiver_email, subject, body):
    message = MIMEMultipart()
    message["From"] = sender_email
    message["To"] = receiver_email
    message["Subject"] = subject
    message.attach(MIMEText(body, "plain"))
    return message


def send_email_smtp(sender_email, app_password, receiver_email, message, smtp_server="smtp.gmail.com", smtp_port=587):
    try:
        with smtplib.SMTP(smtp_server, smtp_port) as server:
            server.starttls()
            server.login(sender_email, app_password)
            server.sendmail(sender_email, receiver_email, message.as_string())
        return True
    except Exception as e:
        print(f"Error sending email: {str(e)}")
        return False


def send_single_email(sender_email, app_password, receiver_email, subject, body):
    message = create_email_message(sender_email, receiver_email, subject, body)
    return send_email_smtp(sender_email, app_password, receiver_email, message)


def send_email_from_object(sender_email, app_password, email_object):
    """
    Send email from a single email object (from JSON list)
    
    Args:
        sender_email (str): Sender's email address
        app_password (str): Sender's app password
        email_object (dict): Single email object with recipient_email, Subject, and Email body
    
    Returns:
        bool: True if successful, False otherwise
    """
    try:
        recipient_email = email_object.get('recipient_email', '')
        subject = email_object.get('Subject', 'No Subject')
        body = email_object.get('Email body', '')
        
        if not recipient_email:
            print("Error: No recipient email found in email object")
            return False
        
        return send_single_email(sender_email, app_password, recipient_email, subject, body)
        
    except Exception as e:
        print(f"Error processing email object: {str(e)}")
        return False


def main():
    # Get credentials from user input instead of hardcoding
    sender_email = input("Enter sender email: ").strip()
    app_password = input("Enter app password: ").strip()
    receiver_email = input("Enter receiver email: ").strip()
    
    subject = input("Enter email subject (default: 'Test Email via Gmail SMTP'): ").strip()
    if not subject:
        subject = "Test Email via Gmail SMTP"
    
    body = input("Enter email body (default: test message): ").strip()
    if not body:
        body = "Hi! This is a test email sent from Python using Gmail SMTP."
    
    if not sender_email or not app_password or not receiver_email:
        print("Error: Email and password are required!")
        return
    
    success = send_single_email(sender_email, app_password, receiver_email, subject, body)
    
    if success:
        print("Email sent successfully.")
    else:
        print("Failed to send email.")


if __name__ == "__main__":
    main()
