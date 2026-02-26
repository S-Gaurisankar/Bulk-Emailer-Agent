# 🔧 Troubleshooting Guide

**Having issues? This guide will help you fix the most common problems!**

---

## 🚨 Installation Problems

### ❌ "Python is not recognized as an internal or external command"

**Problem:** Python isn't installed or not in PATH

**Solution:**

1. Download Python from [python.org](https://www.python.org/downloads/)
2. **IMPORTANT**: Check "Add Python to PATH" during installation
3. Restart your computer
4. Test: Open Command Prompt, type `python --version`

### ❌ "pip is not recognized"

**Problem:** pip (Python package installer) not found

**Solution:**

1. Reinstall Python with "Add to PATH" checked
2. Or download get-pip.py and run: `python get-pip.py`

### ❌ INSTALL.bat fails

**Problem:** Installation script encounters errors

**Solution:**

1. Run Command Prompt as Administrator
2. Navigate to email-agent folder: `cd Desktop\email-agent`
3. Run: `pip install -r requirements.txt`
4. Run: `python verify_dependencies.py`

---

## 📧 Email Problems

### ❌ "Invalid credentials" or "Authentication failed"

**Problem:** Wrong email credentials

**Solutions:**

1. **Use App Password, NOT regular Gmail password**
2. Make sure 2-Factor Authentication is enabled on Gmail
3. Generate new App Password:
   - Gmail → Account → Security → App passwords
   - Generate → Save the 16-character code
4. Double-check email address spelling

### ❌ "Connection timed out" or "Connection refused"

**Problem:** Network or Gmail server issues

**Solutions:**

1. Check internet connection
2. Try again in a few minutes (Gmail servers might be busy)
3. Check if antivirus/firewall is blocking the app
4. Temporarily disable VPN if using one

### ❌ Emails going to spam folder

**Problem:** Emails being marked as spam

**Solutions:**

1. **Increase delays** between emails (try 60-90 seconds)
2. **Test with yourself first** - send emails to your own addresses
3. **Improve email content:**
   - Avoid too many sales words
   - Include recipient's name and company
   - Write genuine, helpful content
4. **Start small** - send to 5-10 people first

---

## 📁 File Problems

### ❌ "File not found" or "No such file or directory"

**Problem:** App can't find your CSV or template files

**Solutions:**

1. **Check file paths** - make sure files exist where you specified
2. **Close files** - don't have Excel/Word open with the files
3. **Use Browse buttons** - don't type paths manually
4. **Check file extensions**:
   - CSV file should end in `.csv`
   - Template should end in `.docx`

### ❌ "Template processing failed" or "Invalid template"

**Problem:** Word template has issues

**Solutions:**

1. **Save template again** in Word as `.docx` format
2. **Check template tags**:
   - Use `<Name>` not `Name` or `{Name}`
   - Angle brackets < > are required
   - Tag names must match CSV columns exactly
3. **Simple test**: Create basic template with just "Dear `<Name>`"
4. **Avoid complex Word features** - keep template simple

### ❌ "CSV parsing error" or "Column not found"

**Problem:** CSV file format issues

**Solutions:**

1. **Check column names** - must be exactly:
   `Name,Email,Company,Role,Location,Category1,Category2`
2. **Save as CSV** - not Excel (.xlsx) format
3. **Remove empty rows** at the bottom of the file
4. **Check for special characters** in data (commas, quotes)
5. **Open in Notepad** to see raw CSV format

---

## 🖥️ App Problems

### ❌ GUI window doesn't open or crashes

**Problem:** App fails to start

**Solutions:**

1. **Run from Command Prompt**:
   ```
   cd Desktop\email-agent
   python email_sender_gui.py
   ```
2. Check for error messages
3. **Update Python**: Reinstall latest version
4. **Check dependencies**: Run `python verify_dependencies.py`

### ❌ "Preview not working" or "Generate Preview fails"

**Problem:** Email preview doesn't show

**Solutions:**

1. **Select both files first** (CSV and template)
2. **Check file formats** (.csv and .docx)
3. **Try with sample files** from SAMPLE_FILES.md
4. Look at error messages in the app

### ❌ App freezes or becomes unresponsive

**Problem:** App stops responding

**Solutions:**

1. **Wait a moment** - it might be processing
2. **Close and restart** the app
3. **Check file sizes** - large files take longer
4. **Restart computer** if persistent

---

## ⚡ Performance Problems

### ❌ App is very slow

**Problem:** App takes too long to process

**Solutions:**

1. **Smaller batches** - process 50-100 contacts at a time
2. **Close other programs** to free up memory
3. **Check antivirus** - it might be scanning files
4. **Faster computer** - complex templates need more power

### ❌ Emails sending too slowly

**Problem:** Long delays between emails

**Solutions:**

1. **Reduce delay times** in app settings (but not below 30 seconds)
2. **This is normal** - delays prevent spam detection
3. **Be patient** - 100 emails with 60s delays = 100 minutes

---

## 🆘 Getting More Help

### Step 1: Check Error Messages

- Look at the app's progress window for specific error messages
- Write down the exact error text

### Step 2: Test with Simple Files

- Use the sample files from SAMPLE_FILES.md
- Send test emails to yourself first

### Step 3: Check the Basics

- Gmail App Password (not regular password)
- 2-Factor Authentication enabled
- Files exist and are correct format
- Python installed with PATH

### Step 4: Test in Small Steps

1. First: Test with 1 contact (yourself)
2. Then: Test with 2-3 contacts you know
3. Finally: Use your full contact list

### Still Stuck?

1. **Read error messages carefully** - they usually tell you what's wrong
2. **Try the sample files** to rule out file format issues
3. **Test with minimal setup** (1 contact, simple template)
4. **Check all steps** in INSTALLATION_GUIDE.md again

## ✅ Prevention Tips

1. **Always test first** with small groups
2. **Keep backups** of your CSV and template files
3. **Start with simple templates** before making complex ones
4. **Monitor your first few sends** to catch issues early
5. **Keep your App Password secure** and don't share it

**Remember**: Most problems are caused by file format issues or incorrect Gmail setup. Double-check these first!
