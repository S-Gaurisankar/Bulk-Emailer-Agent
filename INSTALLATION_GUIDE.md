# 📧 Email Sender App - Installation Guide for Non-Technical Users

This guide will help you install and use the Bulk Email Sender app, even if you're not technical!

## 🎯 What This App Does

This app helps you send personalized emails to many people at once using:
- A list of contacts (in a CSV file, like Excel)
- An email template (Word document)
- Your Gmail account

## 📋 What You'll Need

1. **A Windows computer** (this guide is for Windows)
2. **Gmail account** with 2-factor authentication
3. **Microsoft Word** (to create email templates)
4. **Excel or Google Sheets** (to create contact lists)

---

## 🚀 Step 1: Install Python

Python is the software that runs this app.

1. **Download Python:**
   - Go to: https://www.python.org/downloads/
   - Click the big yellow "Download Python" button
   - Save the file to your computer

2. **Install Python:**
   - Double-click the downloaded file
   - ⚠️ **IMPORTANT**: Check the box "Add Python to PATH" at the bottom
   - Click "Install Now"
   - Wait for installation to complete
   - Click "Close"

3. **Verify Python is installed:**
   - Press `Windows Key + R`
   - Type `cmd` and press Enter
   - Type `python --version` and press Enter
   - You should see something like "Python 3.11.x"

---

## 🚀 Step 2: Download the Email App

1. **Get the app files:**
   - Download the email-agent folder to your Desktop
   - Make sure all files are in a folder called `email-agent`

2. **Install the app:**
   - Double-click `INSTALL.bat` (this will be created)
   - Wait for installation to complete
   - You'll see "Installation complete!" when done

---

## 🚀 Step 3: Set Up Gmail App Password

🔐 **Important**: You need a special password for apps, not your regular Gmail password!

1. **Enable 2-Factor Authentication:**
   - Go to: https://myaccount.google.com/security
   - Sign in to your Gmail account
   - Find "2-Step Verification" and turn it ON
   - Follow the setup steps

2. **Create App Password:**
   - In the same Security page, look for "App passwords"
   - Click on "App passwords"
   - Select "Mail" and "Windows Computer"
   - Click "Generate"
   - **Copy the 16-character password** (like: abcd efgh ijkl mnop)
   - Save this password - you'll need it in the app!

---

## 🚀 Step 4: Prepare Your Files

### 📊 Create Contact List (CSV file)

1. **Open Excel or Google Sheets**
2. **Create columns** with these exact names:
   ```
   Name | Email | Company | Role | Location | Category1 | Category2
   ```

3. **Add your contacts:**
   ```
   John Smith | john@company.com | ABC Corp | Manager | New York | VIP | Tech
   Jane Doe | jane@business.com | XYZ Ltd | Director | California | Standard | Finance
   ```

4. **Save as CSV:**
   - File → Save As
   - Choose "CSV (Comma delimited)" format
   - Save as `my_contacts.csv`

### 📝 Create Email Template (Word document)

1. **Open Microsoft Word**
2. **Write your email** using these special tags:
   ```
   Dear <Name>,

   I hope this email finds you well. I'm reaching out to <Company> 
   because of your role as <Role> in <Location>.

   [Your message here]

   Best regards,
   Your Name
   ```

3. **Save the document:**
   - Save as `my_template.docx`
   - Remember where you saved it!

**Available tags:**
- `<Name>` - Person's name
- `<Email>` - Person's email
- `<Company>` - Company name
- `<Role>` - Person's job title
- `<Location>` - Location
- `<Category1>` and `<Category2>` - Custom categories

---

## 🚀 Step 5: Use the App

### 🖥️ Start the App

1. **Navigate to the email-agent folder**
2. **Double-click `run_email_sender.bat`**
3. **The app window opens!**

### ⚙️ Configure Settings

1. **Email Configuration:**
   - **Sender Email**: Your Gmail address (like: yourname@gmail.com)
   - **App Password**: The 16-character password from Step 3
   - **Email Subject**: Custom subject or leave empty for auto-generated

2. **Time Settings:**
   - **Min Delay**: Minimum seconds between emails (recommended: 50)
   - **Max Delay**: Maximum seconds between emails (recommended: 75)
   - This helps avoid spam detection

### 📂 Select Files

1. **Contacts CSV**: Click "Browse" and select your contact list file
2. **Email Template**: Click "Browse" and select your Word template

### 👁️ Preview Email

1. **Click "Show Preview"** (button on the right)
2. **Click "Generate Preview"**
3. **Check your email** - make sure it looks right!
4. **Adjust template or subject** if needed

### 📧 Send Emails

1. **Click "Start Sending Emails"**
2. **Watch the progress** - you'll see:
   - Which email is being sent
   - Success/failure status
   - Countdown to next email
3. **Use "Stop" button** if you need to pause

---

## ❗ Troubleshooting

### Problem: "Invalid credentials" error
**Solution:** 
- Make sure you're using the App Password, not your regular Gmail password
- Double-check the 16-character App Password is correct

### Problem: "File not found" error
**Solution:**
- Make sure your CSV and Word files exist
- Check the file paths are correct
- Files should not be open in other programs

### Problem: "Template error" 
**Solution:**
- Make sure your Word document isn't corrupted
- Check that placeholder tags like `<Name>` match your CSV columns exactly
- Save the Word document and try again

### Problem: Python not found
**Solution:**
- Reinstall Python and make sure to check "Add Python to PATH"
- Restart your computer after installing Python

### Problem: Emails going to spam
**Solution:**
- Use longer delays between emails (try 60-90 seconds)
- Test with a small group first
- Make sure your email content isn't too "sales-y"

---

## 🔒 Security Tips

- ✅ **DO**: Use Gmail App Passwords
- ✅ **DO**: Test with a small group first (2-3 people)
- ✅ **DO**: Keep your App Password private
- ❌ **DON'T**: Share your App Password with anyone
- ❌ **DON'T**: Use your regular Gmail password
- ❌ **DON'T**: Send emails without permission

---

## 📞 Getting Help

If you're stuck:

1. **Check the error messages** in the app's progress window
2. **Try with a smaller test group** (1-2 contacts) first
3. **Double-check your Gmail App Password**
4. **Make sure your CSV file has the right column names**

---

## 🎉 Success!

Once everything is working:
- You can send personalized emails to hundreds of contacts
- Each email will be customized with their name, company, etc.
- The app will automatically pace the emails to avoid spam detection
- You can track progress and see exactly what's happening

**Remember**: Always test with a small group first and make sure you have permission to email your contacts! 