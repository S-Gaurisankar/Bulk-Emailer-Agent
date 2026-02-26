#!/usr/bin/env python3
"""
Email Sender GUI Application
"""

import tkinter as tk
from tkinter import ttk, filedialog, messagebox, scrolledtext
import threading
import time
import random
from datetime import datetime, timedelta
import os

from send_email import send_email_from_object
from template_engine import generate_emails
from csv_parser import parse_csv_to_json


class EmailSenderGUI:
    def __init__(self, root):
        self.root = root
        self.root.title("Bulk Email Sender")
        self.root.geometry("500x650")
        self.root.resizable(True, True)
        
        # Variables
        self.sender_email = tk.StringVar()
        self.app_password = tk.StringVar()
        self.email_subject = tk.StringVar()
        self.csv_file_path = tk.StringVar()
        self.template_file_path = tk.StringVar()
        self.min_delay = tk.StringVar(value="50")
        self.max_delay = tk.StringVar(value="75")
        
        # Leave paths empty - user must select their own files
        # No automatic defaults to ensure user choice is respected
        
        self.is_sending = False
        
        self.create_widgets()
    
    def create_widgets(self):
        # Main frame with two columns
        main_frame = ttk.Frame(self.root, padding="10")
        main_frame.grid(row=0, column=0, sticky=(tk.W, tk.E, tk.N, tk.S))
        
        # Configure grid weights
        self.root.columnconfigure(0, weight=1)
        self.root.rowconfigure(0, weight=1)
        main_frame.columnconfigure(0, weight=0)  # Left column fixed width
        main_frame.columnconfigure(1, weight=1)  # Right column expandable
        main_frame.rowconfigure(0, weight=1)
        
        # Left panel for inputs and controls
        left_panel = ttk.Frame(main_frame, padding="0 10 0 0")
        left_panel.grid(row=0, column=0, sticky=(tk.W, tk.N, tk.S))
        left_panel.columnconfigure(1, weight=1)
        
        # Right panel for preview (initially hidden)
        self.right_panel = ttk.Frame(main_frame, padding="10 0 0 0")
        self.right_panel.grid(row=0, column=1, sticky=(tk.W, tk.E, tk.N, tk.S))
        self.right_panel.columnconfigure(0, weight=1)
        self.right_panel.rowconfigure(1, weight=1)
        self.right_panel.grid_remove()  # Initially hidden
        
        # Title
        title_label = ttk.Label(left_panel, text="Bulk Email Sender", font=("Arial", 16, "bold"))
        title_label.grid(row=0, column=0, columnspan=3, pady=(0, 20))
        
        # Email Configuration Section
        config_frame = ttk.LabelFrame(left_panel, text="Email Configuration", padding="10")
        config_frame.grid(row=1, column=0, columnspan=3, sticky=(tk.W, tk.E), pady=(0, 10))
        config_frame.columnconfigure(1, weight=1)
        
        # Sender Email
        ttk.Label(config_frame, text="Sender Email:").grid(row=0, column=0, sticky=tk.W, padx=(0, 10))
        email_entry = ttk.Entry(config_frame, textvariable=self.sender_email, width=30)
        email_entry.grid(row=0, column=1, sticky=(tk.W, tk.E), pady=2)
        
        # App Password
        ttk.Label(config_frame, text="App Password:").grid(row=1, column=0, sticky=tk.W, padx=(0, 10))
        password_entry = ttk.Entry(config_frame, textvariable=self.app_password, show="*", width=30)
        password_entry.grid(row=1, column=1, sticky=(tk.W, tk.E), pady=2)
        
        # Email Subject
        ttk.Label(config_frame, text="Email Subject:").grid(row=2, column=0, sticky=tk.W, padx=(0, 10))
        subject_entry = ttk.Entry(config_frame, textvariable=self.email_subject, width=30)
        subject_entry.grid(row=2, column=1, sticky=(tk.W, tk.E), pady=2)
        subject_entry.insert(0, "Custom subject (use <Name>, <Company> tags) or leave empty for auto")
        
        # Bind subject change to auto-update preview
        self.email_subject.trace('w', self.on_subject_change)
        
        # Time Interval Section
        ttk.Label(config_frame, text="Delay Between Emails:").grid(row=3, column=0, sticky=tk.W, padx=(0, 10))
        delay_frame = ttk.Frame(config_frame)
        delay_frame.grid(row=3, column=1, sticky=(tk.W, tk.E), pady=2)
        
        ttk.Label(delay_frame, text="Min:").grid(row=0, column=0, padx=(0, 5))
        min_delay_entry = ttk.Entry(delay_frame, textvariable=self.min_delay, width=8)
        min_delay_entry.grid(row=0, column=1, padx=(0, 10))
        
        ttk.Label(delay_frame, text="Max:").grid(row=0, column=2, padx=(0, 5))
        max_delay_entry = ttk.Entry(delay_frame, textvariable=self.max_delay, width=8)
        max_delay_entry.grid(row=0, column=3, padx=(0, 10))
        
        ttk.Label(delay_frame, text="seconds").grid(row=0, column=4)
        
        # File Selection Section  
        files_frame = ttk.LabelFrame(left_panel, text="File Selection", padding="10")
        files_frame.grid(row=2, column=0, columnspan=3, sticky=(tk.W, tk.E), pady=(0, 10))
        files_frame.columnconfigure(1, weight=1)
        
        # CSV File
        ttk.Label(files_frame, text="Contacts CSV:").grid(row=0, column=0, sticky=tk.W, padx=(0, 10))
        csv_entry = ttk.Entry(files_frame, textvariable=self.csv_file_path, width=30)
        csv_entry.grid(row=0, column=1, sticky=(tk.W, tk.E), pady=2, padx=(0, 10))
        csv_entry.insert(0, "Click Browse to select CSV file...")
        csv_entry.config(state='readonly')
        ttk.Button(files_frame, text="Browse", command=self.browse_csv).grid(row=0, column=2, pady=2)
        
        # Template File
        ttk.Label(files_frame, text="Email Template:").grid(row=1, column=0, sticky=tk.W, padx=(0, 10))
        template_entry = ttk.Entry(files_frame, textvariable=self.template_file_path, width=30)
        template_entry.grid(row=1, column=1, sticky=(tk.W, tk.E), pady=2, padx=(0, 10))
        template_entry.insert(0, "Click Browse to select template file...")
        template_entry.config(state='readonly')
        ttk.Button(files_frame, text="Browse", command=self.browse_template).grid(row=1, column=2, pady=2)
        
        # Control Buttons
        button_frame = ttk.Frame(left_panel)
        button_frame.grid(row=3, column=0, columnspan=3, pady=10)
        
        self.send_button = ttk.Button(button_frame, text="Start Sending Emails", command=self.start_sending)
        self.send_button.grid(row=0, column=0, padx=(0, 5))
        
        self.stop_button = ttk.Button(button_frame, text="Stop", command=self.stop_sending, state=tk.DISABLED)
        self.stop_button.grid(row=0, column=1, padx=5)
        
        # Preview toggle button
        self.preview_button = ttk.Button(button_frame, text="Show Preview", command=self.toggle_preview)
        self.preview_button.grid(row=0, column=2, padx=(5, 0))
        
        # Progress Section (in left panel)
        progress_frame = ttk.LabelFrame(left_panel, text="Progress", padding="10")
        progress_frame.grid(row=4, column=0, columnspan=3, sticky=(tk.W, tk.E, tk.N, tk.S), pady=(0, 10))
        progress_frame.columnconfigure(0, weight=1)
        progress_frame.rowconfigure(1, weight=1)
        
        # Progress bar
        self.progress = ttk.Progressbar(progress_frame, mode='determinate')
        self.progress.grid(row=0, column=0, sticky=(tk.W, tk.E), pady=(0, 10))
        
        # Status text area (reduced height)
        self.status_text = scrolledtext.ScrolledText(progress_frame, height=8, width=50)
        self.status_text.grid(row=1, column=0, sticky=(tk.W, tk.E, tk.N, tk.S))
        
        # Status labels
        status_info_frame = ttk.Frame(left_panel)
        status_info_frame.grid(row=5, column=0, columnspan=3, pady=5)
        
        self.current_status = ttk.Label(status_info_frame, text="Ready to send emails", foreground="blue")
        self.current_status.grid(row=0, column=0, padx=10)
        
        self.countdown_label = ttk.Label(status_info_frame, text="", foreground="orange")
        self.countdown_label.grid(row=0, column=1, padx=10)
        
        # Email Preview Section (in right panel)
        preview_frame = ttk.LabelFrame(self.right_panel, text="Email Preview", padding="10")
        preview_frame.grid(row=0, column=0, sticky=(tk.W, tk.E, tk.N, tk.S))
        preview_frame.columnconfigure(0, weight=1)
        preview_frame.rowconfigure(1, weight=1)
        
        # Preview controls
        preview_controls = ttk.Frame(preview_frame)
        preview_controls.grid(row=0, column=0, sticky=(tk.W, tk.E), pady=(0, 10))
        
        ttk.Button(preview_controls, text="Generate Preview", command=self.generate_preview).grid(row=0, column=0, padx=(0, 10))
        self.preview_status = ttk.Label(preview_controls, text="Select files and click 'Generate Preview'", foreground="gray")
        self.preview_status.grid(row=0, column=1)
        
        # Preview text area
        self.preview_text = scrolledtext.ScrolledText(preview_frame, height=20, width=60, wrap=tk.WORD)
        self.preview_text.grid(row=1, column=0, sticky=(tk.W, tk.E, tk.N, tk.S))
        self.preview_text.config(state=tk.DISABLED)
    
    def browse_csv(self):
        filename = filedialog.askopenfilename(
            title="Select CSV file",
            filetypes=[("CSV files", "*.csv"), ("All files", "*.*")]
        )
        if filename:
            self.csv_file_path.set(filename)
            # Auto-generate preview if template is also selected
            self.auto_preview_if_ready()
    
    def browse_template(self):
        filename = filedialog.askopenfilename(
            title="Select Email Template",
            filetypes=[("Word documents", "*.docx"), ("All files", "*.*")]
        )
        if filename:
            self.template_file_path.set(filename)
            # Auto-generate preview if CSV is also selected
            self.auto_preview_if_ready()
    
    def auto_preview_if_ready(self):
        """Auto-generate preview if both files are selected and preview is visible"""
        if self.right_panel.winfo_viewable():
            csv_path = self.csv_file_path.get().strip()
            template_path = self.template_file_path.get().strip()
            
            if (csv_path and not csv_path.startswith("Click Browse") and 
                template_path and not template_path.startswith("Click Browse") and
                os.path.exists(csv_path) and os.path.exists(template_path)):
                self.generate_preview()
    
    def generate_preview(self):
        """Generate and display email preview"""
        try:
            # Validate required files
            csv_path = self.csv_file_path.get().strip()
            template_path = self.template_file_path.get().strip()
            
            if not csv_path or csv_path.startswith("Click Browse"):
                self.preview_status.config(text="Please select a CSV file first", foreground="red")
                return
            
            if not template_path or template_path.startswith("Click Browse"):
                self.preview_status.config(text="Please select a template file first", foreground="red")
                return
            
            if not os.path.exists(csv_path):
                self.preview_status.config(text=f"CSV file not found: {csv_path}", foreground="red")
                return
            
            if not os.path.exists(template_path):
                self.preview_status.config(text=f"Template file not found: {template_path}", foreground="red")
                return
            
            # Load contacts and generate preview
            self.preview_status.config(text="Generating preview...", foreground="blue")
            self.root.update_idletasks()
            
            contacts = parse_csv_to_json(csv_path)
            if not contacts:
                self.preview_status.config(text="No contacts found in CSV file", foreground="red")
                return
            
            # Use first contact for preview
            first_contact = contacts[0]
            
            # Get custom subject if provided
            custom_subject = self.email_subject.get().strip()
            if custom_subject and not custom_subject.startswith("Custom subject"):
                email_objects = generate_emails([first_contact], template_path, custom_subject=custom_subject)
                subject_type = "Custom"
            else:
                email_objects = generate_emails([first_contact], template_path)
                subject_type = "Auto-generated"
            
            if email_objects:
                email_obj = email_objects[0]
                
                # Create preview text
                preview_content = f"""PREVIEW EMAIL (Using: {first_contact.get('Name', 'Unknown')} from {first_contact.get('Company', 'Unknown Company')})

📧 SUBJECT ({subject_type}):
{email_obj['Subject']}

📝 EMAIL BODY:
{email_obj['Email body']}

👤 RECIPIENT: {email_obj.get('recipient_name', 'Unknown')} ({email_obj.get('recipient_email', 'No email')})

ℹ️  This preview uses the first contact from your CSV file. All contacts will receive similar personalized emails.
"""
                
                # Display preview
                self.preview_text.config(state=tk.NORMAL)
                self.preview_text.delete(1.0, tk.END)
                self.preview_text.insert(1.0, preview_content)
                self.preview_text.config(state=tk.DISABLED)
                
                self.preview_status.config(text=f"Preview generated using {first_contact.get('Name', 'first contact')}", foreground="green")
            else:
                self.preview_status.config(text="Failed to generate email preview", foreground="red")
                
        except Exception as e:
            self.preview_status.config(text=f"Preview error: {str(e)}", foreground="red")
    
    def log_message(self, message):
        """Add message to status text area"""
        self.status_text.insert(tk.END, f"{datetime.now().strftime('%H:%M:%S')} - {message}\n")
        self.status_text.see(tk.END)
        self.root.update_idletasks()
    
    def validate_inputs(self):
        """Validate user inputs"""
        if not self.sender_email.get().strip():
            messagebox.showerror("Error", "Please enter sender email")
            return False
        
        if not self.app_password.get().strip():
            messagebox.showerror("Error", "Please enter app password")
            return False
        
        csv_path = self.csv_file_path.get().strip()
        if not csv_path or csv_path.startswith("Click Browse"):
            messagebox.showerror("Error", "Please select a CSV file")
            return False
        
        if not os.path.exists(csv_path):
            messagebox.showerror("Error", f"CSV file not found: {csv_path}")
            return False
        
        template_path = self.template_file_path.get().strip()
        if not template_path or template_path.startswith("Click Browse"):
            messagebox.showerror("Error", "Please select a template file")
            return False
        
        if not os.path.exists(template_path):
            messagebox.showerror("Error", f"Template file not found: {template_path}")
            return False
        
        return True
    
    def start_sending(self):
        """Start the email sending process"""
        if not self.validate_inputs():
            return
        
        if self.is_sending:
            messagebox.showwarning("Warning", "Email sending is already in progress")
            return
        
        # Validate inputs
        if not self.sender_email.get().strip():
            messagebox.showerror("Error", "Please enter sender email")
            return
        if not self.app_password.get().strip():
            messagebox.showerror("Error", "Please enter app password")
            return
        if not self.csv_file_path.get().strip() or not os.path.exists(self.csv_file_path.get()):
            messagebox.showerror("Error", "Please select a valid CSV file")
            return
        if not self.template_file_path.get().strip() or not os.path.exists(self.template_file_path.get()):
            messagebox.showerror("Error", "Please select a valid template file")
            return
            
        # Validate delay values
        try:
            min_delay = int(self.min_delay.get()) if self.min_delay.get().isdigit() else 50
            max_delay = int(self.max_delay.get()) if self.max_delay.get().isdigit() else 75
            if min_delay < 1 or max_delay < 1:
                messagebox.showerror("Error", "Delay values must be positive numbers")
                return
            if min_delay > 300 or max_delay > 300:
                messagebox.showerror("Error", "Delay values should not exceed 300 seconds (5 minutes)")
                return
        except ValueError:
            messagebox.showerror("Error", "Please enter valid numbers for delay times")
            return
        
        # Start sending in a separate thread
        self.sending_thread = threading.Thread(target=self.send_emails_thread, daemon=True)
        self.sending_thread.start()
    
    def stop_sending(self):
        """Stop the email sending process"""
        self.is_sending = False
        self.current_status.config(text="Stopping...", foreground="red")
    
    def send_emails_thread(self):
        """Email sending logic in separate thread"""
        try:
            self.is_sending = True
            self.send_button.config(state=tk.DISABLED)
            self.stop_button.config(state=tk.NORMAL)
            
            # Clear previous logs
            self.status_text.delete(1.0, tk.END)
            
            self.log_message("Starting email sending process...")
            self.current_status.config(text="Loading contacts...", foreground="blue")
            
            # Load contacts
            contacts = parse_csv_to_json(self.csv_file_path.get())
            self.log_message(f"Loaded {len(contacts)} contacts")
            
            # Generate emails
            self.current_status.config(text="Generating emails...", foreground="blue")
            
            # Get custom subject from user input
            custom_subject = self.email_subject.get().strip()
            if custom_subject and not custom_subject.startswith("Custom subject"):
                email_objects = generate_emails(contacts, self.template_file_path.get(), custom_subject=custom_subject)
                self.log_message(f"Using custom subject: {custom_subject}")
            else:
                email_objects = generate_emails(contacts, self.template_file_path.get())
                self.log_message("Using auto-generated subjects")
                
            self.log_message(f"Generated {len(email_objects)} email templates")
            
            # Setup progress bar
            self.progress.config(maximum=len(email_objects))
            
            successful = 0
            failed = 0
            
            # Send emails
            for i, email_obj in enumerate(email_objects):
                if not self.is_sending:
                    self.log_message("Email sending stopped by user")
                    break
                
                recipient_name = email_obj.get('recipient_name', 'Unknown')
                recipient_email = email_obj.get('recipient_email', 'Unknown')
                
                self.current_status.config(text=f"Sending email {i+1}/{len(email_objects)}", foreground="green")
                self.log_message(f"Sending to: {recipient_name} ({recipient_email})")
                
                # Send email
                success = send_email_from_object(
                    self.sender_email.get().strip(),
                    self.app_password.get().strip(),
                    email_obj
                )
                
                if success:
                    successful += 1
                    self.log_message(f"✓ Email sent successfully to {recipient_name}")
                else:
                    failed += 1
                    self.log_message(f"✗ Failed to send email to {recipient_name}")
                
                # Update progress
                self.progress.config(value=i+1)
                
                # Add delay (except for last email)
                if i < len(email_objects) - 1:
                    try:
                        min_delay = int(self.min_delay.get()) if self.min_delay.get().isdigit() else 50
                        max_delay = int(self.max_delay.get()) if self.max_delay.get().isdigit() else 75
                        
                        # Ensure min is not greater than max
                        if min_delay > max_delay:
                            min_delay, max_delay = max_delay, min_delay
                        
                        delay_seconds = random.randint(min_delay, max_delay)
                    except ValueError:
                        # Fallback to defaults if invalid input
                        delay_seconds = random.randint(50, 75)
                    
                    next_time = datetime.now() + timedelta(seconds=delay_seconds)
                    self.log_message(f"⏰ Next email at: {next_time.strftime('%H:%M:%S')} (waiting {delay_seconds}s)")
                    
                    # Countdown with stop check
                    for remaining in range(delay_seconds, 0, -1):
                        if not self.is_sending:
                            break
                        mins, secs = divmod(remaining, 60)
                        self.countdown_label.config(text=f"Next email in: {mins:02d}:{secs:02d}")
                        time.sleep(1)
                    
                    self.countdown_label.config(text="")
            
            # Final status
            if self.is_sending:
                self.log_message(f"\n=== COMPLETED ===")
                self.log_message(f"Total: {len(email_objects)}, Successful: {successful}, Failed: {failed}")
                self.current_status.config(text=f"Completed! {successful} sent, {failed} failed", foreground="green")
                messagebox.showinfo("Completed", f"Email sending completed!\nSuccessful: {successful}\nFailed: {failed}")
            
        except Exception as e:
            self.log_message(f"Error: {str(e)}")
            self.current_status.config(text="Error occurred", foreground="red")
            messagebox.showerror("Error", f"An error occurred: {str(e)}")
        
        finally:
            self.is_sending = False
            self.send_button.config(state=tk.NORMAL)
            self.stop_button.config(state=tk.DISABLED)
            self.countdown_label.config(text="")

    def on_subject_change(self, *args):
        """Called when subject field changes - auto-update preview if files are selected and preview is visible"""
        if self.right_panel.winfo_viewable():
            csv_path = self.csv_file_path.get().strip()
            template_path = self.template_file_path.get().strip()
            
            # Only auto-update if both files are already selected
            if (csv_path and not csv_path.startswith("Click Browse") and 
                template_path and not template_path.startswith("Click Browse") and
                os.path.exists(csv_path) and os.path.exists(template_path)):
                self.generate_preview()

    def toggle_preview(self):
        """Toggle the preview panel visibility"""
        if self.right_panel.winfo_viewable():
            # Hide preview
            self.right_panel.grid_remove()
            self.preview_button.config(text="Show Preview")
            self.root.geometry("500x650")  # Narrower window
        else:
            # Show preview
            self.right_panel.grid()
            self.preview_button.config(text="Hide Preview")
            self.root.geometry("1000x650")  # Wider window for two panels
            # Auto-generate preview if files are ready
            self.auto_preview_if_ready()


def main():
    root = tk.Tk()
    app = EmailSenderGUI(root)
    root.mainloop()


if __name__ == "__main__":
    main() 