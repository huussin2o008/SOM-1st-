import json
import os
from cryptography.fernet import Fernet
import random
import string
import tkinter as tk
from tkinter import simpledialog, messagebox, filedialog

# Constants
PASSWORD_FILE = "passwords.json"
KEY_FILE = "key.key"

def generate_key():
    """Generate a new encryption key and save it to a file."""
    key = Fernet.generate_key()
    with open(KEY_FILE, 'wb') as key_file:
        key_file.write(key)

def load_key():
    """Load the encryption key from a file."""
    if not os.path.exists(KEY_FILE):
        generate_key()
    with open(KEY_FILE, 'rb') as key_file:
        return key_file.read()

def encrypt_password(password, fernet):
    """Encrypt a password using Fernet."""
    return fernet.encrypt(password.encode()).decode()

def decrypt_password(encrypted_password, fernet):
    """Decrypt a password using Fernet."""
    return fernet.decrypt(encrypted_password.encode()).decode()

def load_passwords():
    """Load the passwords from the JSON file."""
    if not os.path.exists(PASSWORD_FILE):
        return {}
    with open(PASSWORD_FILE, 'r') as file:
        return json.load(file)

def save_passwords(passwords):
    """Save the passwords to the JSON file."""
    with open(PASSWORD_FILE, 'w') as file:
        json.dump(passwords, file, indent=4)

def add_password_gui(fernet):
    """GUI for adding a new password."""
    service = simpledialog.askstring("Add Password", "Service Name:")
    if not service:
        return
    username = simpledialog.askstring("Add Password", "Username:")
    password = simpledialog.askstring("Add Password", "Password:", show='*')
    if not password:
        return
    passwords = load_passwords()
    if service in passwords:
        messagebox.showerror("Error", f"Service '{service}' already exists.")
        return
    encrypted_password = encrypt_password(password, fernet)
    passwords[service] = {"username": username, "password": encrypted_password}
    save_passwords(passwords)
    messagebox.showinfo("Success", "Password added successfully.")

def view_password_gui(fernet):
    """GUI for viewing a password."""
    service = simpledialog.askstring("View Password", "Service Name:")
    if not service:
        return
    passwords = load_passwords()
    if service not in passwords:
        messagebox.showerror("Error", f"No password found for service '{service}'.")
        return
    data = passwords[service]
    decrypted_password = decrypt_password(data['password'], fernet)
    messagebox.showinfo("View Password", f"Service: {service}\nUsername: {data['username']}\nPassword: {decrypted_password}")

def delete_password_gui():
    """GUI for deleting a password."""
    service = simpledialog.askstring("Delete Password", "Service Name:")
    if not service:
        return
    passwords = load_passwords()
    if service not in passwords:
        messagebox.showerror("Error", f"No password found for service '{service}'.")
        return
    del passwords[service]
    save_passwords(passwords)
    messagebox.showinfo("Success", "Password deleted successfully.")

def update_password_gui(fernet):
    """GUI for updating a password."""
    service = simpledialog.askstring("Update Password", "Service Name:")
    if not service:
        return
    passwords = load_passwords()
    if service not in passwords:
        messagebox.showerror("Error", f"No password found for service '{service}'.")
        return
    new_password = simpledialog.askstring("Update Password", "New Password:", show='*')
    if not new_password:
        return
    encrypted_password = encrypt_password(new_password, fernet)
    passwords[service]['password'] = encrypted_password
    save_passwords(passwords)
    messagebox.showinfo("Success", "Password updated successfully.")

def generate_strong_password_gui():
    """GUI for generating a strong password."""
    length = simpledialog.askinteger("Generate Password", "Enter password length (default 12):", initialvalue=12)
    if not length:
        return
    characters = string.ascii_letters + string.digits + string.punctuation
    strong_password = ''.join(random.choice(characters) for _ in range(length))
    messagebox.showinfo("Generated Password", f"Your strong password is:\n{strong_password}")

def export_passwords_gui(fernet):
    """GUI for exporting all passwords."""
    passwords = load_passwords()
    if not passwords:
        messagebox.showerror("Error", "No passwords to export.")
        return
    exported = []
    for service, data in passwords.items():
        decrypted_password = decrypt_password(data['password'], fernet)
        exported.append(f"Service: {service}\nUsername: {data['username']}\nPassword: {decrypted_password}\n")
    export_content = '\n'.join(exported)
    file_path = filedialog.asksaveasfilename(defaultextension=".txt", filetypes=[("Text files", "*.txt")])
    if file_path:
        with open(file_path, 'w') as file:
            file.write(export_content)
        messagebox.showinfo("Success", "Passwords exported successfully.")

def main_gui():
    key = load_key()
    fernet = Fernet(key)

    root = tk.Tk()
    root.title("Password Manager")

    tk.Button(root, text="Add Password", command=lambda: add_password_gui(fernet), width=25).pack(pady=5)
    tk.Button(root, text="View Password", command=lambda: view_password_gui(fernet), width=25).pack(pady=5)
    tk.Button(root, text="Update Password", command=lambda: update_password_gui(fernet), width=25).pack(pady=5)
    tk.Button(root, text="Delete Password", command=delete_password_gui, width=25).pack(pady=5)
    tk.Button(root, text="Generate Strong Password", command=generate_strong_password_gui, width=25).pack(pady=5)
    tk.Button(root, text="Export Passwords", command=lambda: export_passwords_gui(fernet), width=25).pack(pady=5)
    tk.Button(root, text="Exit", command=root.quit, width=25).pack(pady=5)

    root.mainloop()

if __name__ == "__main__":
    main_gui()
