# Password Manager

## Overview
This Password Manager is a Python-based tool with a graphical user interface (GUI) built using `tkinter`. It allows users to securely store, retrieve, update, delete, and manage passwords for different services.

### Features:
- **Add Password**: Store a new password for a service with encryption.
- **View Password**: Retrieve a stored password securely.
- **Update Password**: Update an existing password.
- **Delete Password**: Remove a stored password.
- **Generate Strong Password**: Generate a secure password of customizable length.
- **Export Passwords**: Export all stored passwords to a text file with decryption.

---

## How to Use

### 1. Prerequisites
Make sure you have Python installed. Additionally, install the required library:
```bash
pip install cryptography
```

### 2. Running the Program
Run the Python script:
```bash
python password_manager.py
```

This will open the GUI.

### 3. Using the GUI
- **Add Password**:
  - Click the "Add Password" button.
  - Enter the service name, username, and password.
  - Click "OK" to save.

- **View Password**:
  - Click the "View Password" button.
  - Enter the service name.
  - The stored username and password will be displayed.

- **Update Password**:
  - Click the "Update Password" button.
  - Enter the service name.
  - Provide a new password to update.

- **Delete Password**:
  - Click the "Delete Password" button.
  - Enter the service name to remove it.

- **Generate Strong Password**:
  - Click the "Generate Strong Password" button.
  - Enter the desired length for the password (default is 12).
  - A strong password will be displayed.

- **Export Passwords**:
  - Click the "Export Passwords" button.
  - Choose a file location to save all stored passwords in decrypted format.

---

## File Details
- `passwords.json`: Stores encrypted passwords.
- `key.key`: Encryption key for securing passwords. This file is auto-generated on first run.

---

## Security Considerations
1. The encryption key (`key.key`) must be kept secure. Losing it will make stored passwords irretrievable.
2. Avoid sharing the `passwords.json` and `key.key` files.
3. Ensure the program is run in a secure environment to prevent unauthorized access.

---

## Dependencies
- Python 3.x
- `cryptography` library

---

## Future Improvements
- Add multi-factor authentication for enhanced security.
- Implement cloud-based backup and synchronization.
- Add a search functionality for easier password retrieval.

---

Enjoy using your secure Password Manager! If you have any questions or issues, feel free to reach out.

