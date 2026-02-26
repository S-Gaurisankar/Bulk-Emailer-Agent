import json
import sys
import os
import re
from docx import Document
from csv_parser import parse_csv_to_json

def read_docx_template(template_path):

    if not os.path.exists(template_path):
        raise FileNotFoundError(f"Template file not found: {template_path}")
    
    try:
        doc = Document(template_path)
        
        full_text = []
        for paragraph in doc.paragraphs:
            full_text.append(paragraph.text)
        
        return '\n'.join(full_text)
        
    except Exception as e:
        raise Exception(f"Error reading template file: {str(e)}")


def replace_template_tags(template_text, contact_data):
    processed_text = template_text
    
    tags = re.findall(r'<(\w+)>', template_text)

    for tag in tags:
        if tag in contact_data:
            processed_text = processed_text.replace(f'<{tag}>', str(contact_data[tag]))
        else:
            processed_text = processed_text.replace(f'<{tag}>', '')
    
    return processed_text


def generate_subject(contact_data):
    company = contact_data.get('Company', 'Unknown Company')
    return f"Women's Tabloid Awards 2025 - {company}"


def generate_emails(json_contacts, template_path, custom_subject=None):
    template_text = read_docx_template(template_path)
    
    email_objects = []
    
    for contact in json_contacts:
        if custom_subject:
            subject = replace_template_tags(custom_subject, contact)
        else:
            subject = generate_subject(contact)
            
        email_body = replace_template_tags(template_text, contact)
        
        # Create email object with recipient email
        email_obj = {
            "recipient_email": contact.get('Email', ''),
            "recipient_name": contact.get('Name', ''),
            "Subject": subject,
            "Email body": email_body
        }
        
        email_objects.append(email_obj)
    
    return email_objects


def print_generated_emails(email_objects, max_display=30):
    print(f"Generated {len(email_objects)} email objects")
    print("="*60)
    
    for i, email in enumerate(email_objects[:max_display], 1):
        print(f"\nEmail {i}:")
        print(f"Subject: {email['Subject']}")
        print(f"Body:\n{email['Email body']}")
        print("-" * 40)
    
    if len(email_objects) > max_display:
        print(f"\n... and {len(email_objects) - max_display} more emails")


def save_emails_to_json(email_objects, output_path):

    try:
        with open(output_path, 'w', encoding='utf-8') as f:
            json.dump(email_objects, f, indent=2)
        print(f"Emails saved to: {output_path}")
    except Exception as e:
        print(f"Error saving emails: {str(e)}")


def main():
    # Get file paths from command line or prompt user
    if len(sys.argv) >= 3:
        json_file = sys.argv[1]
        template_file = sys.argv[2]
    else:
        json_file = input("Enter JSON file path (or press Enter for CSV mode): ").strip()
        template_file = input("Enter template file path: ").strip()
        
        if not template_file:
            print("Error: Template file path is required!")
            return
    
    try:
        # If JSON file provided and exists, use it
        if json_file and os.path.exists(json_file):
            with open(json_file, 'r', encoding='utf-8') as f:
                contacts = json.load(f)
        elif not json_file:
            csv_file = input("Enter CSV file path: ").strip()
            if not csv_file:
                print("Error: CSV file path is required!")
                return
            if not os.path.exists(csv_file):
                print(f"Error: CSV file not found: {csv_file}")
                return
            contacts = parse_csv_to_json(csv_file)
            print(f"Loading contacts from {csv_file}...")
        else:
            print(f"Error: File not found: {json_file}")
            return
        
        # Validate template file
        if not os.path.exists(template_file):
            print(f"Error: Template file not found: {template_file}")
            return
        
        # Generate emails
        print(f"Processing {len(contacts)} contacts...")
        email_objects = generate_emails(contacts, template_file)
        
        # Display results
        print_generated_emails(email_objects)
        
        # Optional: Save to file
        save_choice = input("\nSave emails to JSON file? (y/n): ").lower().strip()
        if save_choice == 'y':
            output_file = input("Enter output file name (default: generated_emails.json): ").strip()
            if not output_file:
                output_file = "generated_emails.json"
            save_emails_to_json(email_objects, output_file)
            
    except Exception as e:  
        print(f"Error: {str(e)}")


if __name__ == "__main__":
    main() 