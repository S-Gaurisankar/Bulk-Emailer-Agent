#!/usr/bin/env python3

import json
import os
import time
import random
from datetime import datetime, timedelta
from send_email import send_email_from_object
from template_engine import generate_emails
from csv_parser import parse_csv_to_json


def countdown_timer(seconds):
    while seconds > 0:
        mins, secs = divmod(seconds, 60)
        timer = f"{mins:02d}:{secs:02d}"
        print(f"\rNext email in: {timer}", end="", flush=True)
        time.sleep(1)
        seconds -= 1
    print("\r" + " " * 20 + "\r", end="", flush=True)  


def generate_and_send_emails(sender_email, app_password, csv_file_path, template_file_path, custom_subject=None):
    try:
        # Generate contacts from CSV
        print("Loading contacts from CSV...")
        contacts = parse_csv_to_json(csv_file_path)
        print(f"Loaded {len(contacts)} contacts")
        
        # Generate email objects using template engine
        print("Generating emails from template...")
        if custom_subject:
            email_objects = generate_emails(contacts, template_file_path, custom_subject=custom_subject)
            print(f"Using custom subject: {custom_subject}")
        else:
            email_objects = generate_emails(contacts, template_file_path)
            print("Using auto-generated subjects")
            
        print(f"Generated {len(email_objects)} email objects")
        print("="*50)
        
        successful = 0
        failed = 0
        
        # Process each email object
        for i, email_obj in enumerate(email_objects, 1):
            recipient_name = email_obj.get('recipient_name', 'Unknown')
            recipient_email = email_obj.get('recipient_email', 'Unknown')
            
            print(f"Processing email {i}/{len(email_objects)}: {recipient_name} ({recipient_email})")
            
            # Send email using the function from send_email.py
            success = send_email_from_object(sender_email, app_password, email_obj)
            
            if success:
                successful += 1
                print(f"✓ Email sent successfully to {recipient_name}")
            else:
                failed += 1
                print(f"✗ Failed to send email to {recipient_name}")
            
            # Add delay between emails (except for the last email)
            if i < len(email_objects):
                # Random delay between 30-60 seconds
                delay_seconds = random.randint(30,50)
                
                # Calculate next email time
                next_email_time = datetime.now() + timedelta(seconds=delay_seconds)
                print(f"⏰ Next email scheduled at: {next_email_time.strftime('%H:%M:%S')}")
                print(f"⏱️  Waiting {delay_seconds} seconds ({delay_seconds//60}m {delay_seconds%60}s)...")
                
                # Show countdown timer
                countdown_timer(delay_seconds)
            
            print("-" * 30)
        
        # Print summary
        print(f"\nBatch email sending completed!")
        print(f"Total: {len(email_objects)}")
        print(f"Successful: {successful}")
        print(f"Failed: {failed}")
        
    except Exception as e:
        print(f"Error in batch processing: {str(e)}")


def send_bulk_emails(sender_email, app_password, csv_file, template_file, custom_subject=None, min_delay=50, max_delay=75):
    """Send bulk emails using template engine and CSV data"""
    try:
        # Generate contacts from CSV
        print("Loading contacts from CSV...")
        contacts = parse_csv_to_json(csv_file)
        print(f"Loaded {len(contacts)} contacts")
        
        # Generate email objects using template engine
        print("Generating emails from template...")
        if custom_subject:
            email_objects = generate_emails(contacts, template_file, custom_subject=custom_subject)
            print(f"Using custom subject: {custom_subject}")
        else:
            email_objects = generate_emails(contacts, template_file)
            print("Using auto-generated subjects")
            
        print(f"Generated {len(email_objects)} email objects")
        print("="*50)
        
        successful = 0
        failed = 0
        
        # Process each email object
        for i, email_obj in enumerate(email_objects, 1):
            recipient_name = email_obj.get('recipient_name', 'Unknown')
            recipient_email = email_obj.get('recipient_email', 'Unknown')
            
            print(f"Processing email {i}/{len(email_objects)}: {recipient_name} ({recipient_email})")
            
            # Send email using the function from send_email.py
            success = send_email_from_object(sender_email, app_password, email_obj)
            
            if success:
                successful += 1
                print(f"✓ Email sent successfully to {recipient_name}")
            else:
                failed += 1
                print(f"✗ Failed to send email to {recipient_name}")
            
            # Add delay between emails (except for the last email)
            if i < len(email_objects) - 1:
                # Random delay using user-specified range
                delay_seconds = random.randint(min_delay, max_delay)
                
                # Calculate next email time
                next_email_time = datetime.now() + timedelta(seconds=delay_seconds)
                print(f"⏰ Next email at: {next_email_time.strftime('%H:%M:%S')}")
                print(f"⏱️  Waiting {delay_seconds} seconds ({delay_seconds//60}m {delay_seconds%60}s)...")
                
                # Wait with countdown
                countdown_timer(delay_seconds)
            
            print("-" * 30)
        
        # Print summary
        print(f"\nBatch email sending completed!")
        print(f"Total: {len(email_objects)}")
        print(f"Successful: {successful}")
        print(f"Failed: {failed}")
        
    except Exception as e:
        print(f"Error in batch processing: {str(e)}")


def main():
    """Main function to handle command line arguments and send emails"""
    print("🚀 Bulk Email Sender")
    print("=" * 50)
    
    # Get user inputs
    sender_email = input("📧 Enter your email address: ").strip()
    if not sender_email:
        print("❌ Email address is required")
        return
    
    app_password = input("🔑 Enter your app password: ").strip()
    if not app_password:
        print("❌ App password is required")
        return
    
    csv_file = input("📄 Enter path to contacts CSV file: ").strip()
    if not csv_file or not os.path.exists(csv_file):
        print("❌ Please provide a valid CSV file path")
        return
    
    template_file = input("📝 Enter path to template file: ").strip()
    if not template_file or not os.path.exists(template_file):
        print("❌ Please provide a valid template file path")
        return
    
    custom_subject = input("✉️  Enter custom subject (or press Enter for auto-generated): ").strip()
    
    # Get delay settings
    print("\n⏱️  Email Delay Settings")
    print("Recommended: 50-75 seconds to avoid spam detection")
    
    try:
        min_delay = input("Min delay between emails (seconds) [50]: ").strip()
        min_delay = int(min_delay) if min_delay.isdigit() else 50
        
        max_delay = input("Max delay between emails (seconds) [75]: ").strip()
        max_delay = int(max_delay) if max_delay.isdigit() else 75
        
        # Ensure min is not greater than max
        if min_delay > max_delay:
            min_delay, max_delay = max_delay, min_delay
            print(f"⚠️  Swapped min/max values: {min_delay}-{max_delay} seconds")
        
        if min_delay < 1:
            min_delay = 1
        if max_delay < 1:
            max_delay = 1
        
        print(f"✅ Using delay range: {min_delay}-{max_delay} seconds")
    except ValueError:
        min_delay, max_delay = 50, 75
        print("⚠️  Invalid input, using default delay: 50-75 seconds")
    
    print(f"\n📊 Processing emails...")
    print(f"⚠️  Random delays of {min_delay}-{max_delay} seconds between emails")
    print("Press Ctrl+C to stop at any time\n")
    
    try:
        send_bulk_emails(sender_email, app_password, csv_file, template_file, 
                        custom_subject if custom_subject else None, min_delay, max_delay)
    except KeyboardInterrupt:
        print("\n\n⏹️  Process interrupted by user")
    except Exception as e:
        print(f"\n❌ Error: {e}")


if __name__ == "__main__":
    main() 