#!/usr/bin/env python3
"""
Dependency verification script for Email Sender Application
Run this script to verify all required dependencies are properly installed.
"""

import sys

def test_builtin_modules():
    """Test all built-in Python modules used by the application"""
    try:
        import smtplib
        import json
        import os
        import csv
        import threading
        import time
        import random
        import datetime
        import sys
        import re
        from email.mime.text import MIMEText
        from email.mime.multipart import MIMEMultipart
        print("✅ All built-in Python modules imported successfully")
        return True
    except ImportError as e:
        print(f"❌ Built-in module import failed: {e}")
        return False

def test_tkinter():
    """Test tkinter GUI library"""
    try:
        import tkinter as tk
        from tkinter import ttk, filedialog, messagebox, scrolledtext
        print("✅ Tkinter GUI library available")
        return True
    except ImportError as e:
        print(f"❌ Tkinter not available: {e}")
        print("   Install tkinter: sudo apt-get install python3-tk (Linux)")
        return False

def test_external_packages():
    """Test external packages from requirements.txt"""
    try:
        from docx import Document
        import docx
        print(f"✅ python-docx v{docx.__version__} installed")
        return True
    except ImportError as e:
        print(f"❌ python-docx not available: {e}")
        print("   Install with: pip install python-docx>=0.8.11")
        return False

def test_application_modules():
    """Test that all application modules can be imported"""
    try:
        import send_email
        import template_engine
        import csv_parser
        import batch_email_sender
        import email_sender_gui
        print("✅ All application modules import successfully")
        return True
    except ImportError as e:
        print(f"❌ Application module import failed: {e}")
        return False

def main():
    print("=" * 60)
    print("EMAIL SENDER APPLICATION - DEPENDENCY VERIFICATION")
    print("=" * 60)
    print()
    
    tests = [
        ("Built-in Python modules", test_builtin_modules),
        ("Tkinter GUI library", test_tkinter), 
        ("External packages", test_external_packages),
        ("Application modules", test_application_modules)
    ]
    
    results = []
    for test_name, test_func in tests:
        print(f"Testing {test_name}...")
        success = test_func()
        results.append(success)
        print()
    
    print("=" * 60)
    print("VERIFICATION SUMMARY")
    print("=" * 60)
    
    if all(results):
        print("🎉 ALL DEPENDENCIES VERIFIED!")
        print("Your email sender application is ready to run.")
        print()
        print("To start the application:")
        print("  GUI:          python email_sender_gui.py")
        print("  Command line: python batch_email_sender.py")
    else:
        print("❌ SOME DEPENDENCIES MISSING!")
        print("Please install missing dependencies and run this script again.")
        print()
        print("Install dependencies with:")
        print("  pip install -r requirements.txt")
        
    return all(results)

if __name__ == "__main__":
    success = main()
    sys.exit(0 if success else 1) 