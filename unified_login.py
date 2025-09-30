import tkinter as tk
from tkinter import ttk, messagebox
import mysql.connector
from mysql.connector import Error
import subprocess
import sys

class UnifiedLogin:
    def __init__(self):
        self.root = tk.Tk()
        self.root.title("Hospital Management System - Login")
        self.root.geometry("500x400")
        self.root.configure(bg='#2c3e50')
        self.create_login_form()
        
    def create_login_form(self):
        # Main frame
        main_frame = tk.Frame(self.root, bg='#2c3e50')
        main_frame.pack(fill=tk.BOTH, expand=True, padx=40, pady=40)
        
        # Title
        title = tk.Label(main_frame, text="HOSPITAL LOGIN", 
                        font=('Arial', 20, 'bold'), fg='white', bg='#2c3e50')
        title.pack(pady=(0, 30))
        
        # Login type selection
        tk.Label(main_frame, text="Login Type:", font=('Arial', 12), 
                fg='white', bg='#2c3e50').pack(pady=(0, 5))
        self.login_type = ttk.Combobox(main_frame, values=['Admin', 'Staff'], 
                                      font=('Arial', 12), width=20, state='readonly')
        self.login_type.set('Admin')
        self.login_type.pack(pady=(0, 20))
        
        # Username
        tk.Label(main_frame, text="Username:", font=('Arial', 12), 
                fg='white', bg='#2c3e50').pack(pady=(0, 5))
        self.username_entry = tk.Entry(main_frame, font=('Arial', 12), width=25)
        self.username_entry.pack(pady=(0, 20))
        
        # Password
        tk.Label(main_frame, text="Password:", font=('Arial', 12), 
                fg='white', bg='#2c3e50').pack(pady=(0, 5))
        self.password_entry = tk.Entry(main_frame, font=('Arial', 12), width=25, show='*')
        self.password_entry.pack(pady=(0, 30))
        
        # Login button
        login_btn = tk.Button(main_frame, text="LOGIN", command=self.login,
                             bg='#3498db', fg='white', font=('Arial', 14, 'bold'),
                             padx=40, pady=10)
        login_btn.pack()
        
        # Bind Enter key
        self.root.bind('<Return>', lambda e: self.login())
        self.username_entry.focus()
    
    def login(self):
        login_type = self.login_type.get()
        username = self.username_entry.get().strip()
        password = self.password_entry.get().strip()
        
        if not username or not password:
            messagebox.showerror("Error", "Please enter both username and password!")
            return
        
        try:
            connection = mysql.connector.connect(
                host='localhost',
                user='root',
                password='',
                database='hospital'
            )
            cursor = connection.cursor()
            
            if login_type == 'Admin':
                cursor.execute("SELECT username FROM admin WHERE username = %s AND password = %s", 
                              (username, password))
                admin = cursor.fetchone()
                
                if admin:
                    self.root.destroy()
                    subprocess.Popen([sys.executable, "admin_dashboard.py"])
                else:
                    messagebox.showerror("Error", "Invalid admin credentials!")
                    self.password_entry.delete(0, tk.END)
            else:
                cursor.execute("SELECT full_name, login_permitted FROM staff WHERE username = %s AND password = %s", 
                              (username, password))
                staff = cursor.fetchone()
                
                if staff:
                    if staff[1]:
                        messagebox.showinfo("Success", f"Welcome, {staff[0]}!")
                        self.root.destroy()
                        subprocess.Popen([sys.executable, "hospital.py"])
                    else:
                        messagebox.showerror("Access Denied", "Login permission not granted by administrator!")
                else:
                    messagebox.showerror("Error", "Invalid staff credentials!")
                    self.password_entry.delete(0, tk.END)
                    
        except Error as e:
            messagebox.showerror("Database Error", f"Error: {e}")
        finally:
            if connection.is_connected():
                cursor.close()
                connection.close()
    
    def run(self):
        self.root.mainloop()

if __name__ == "__main__":
    app = UnifiedLogin()
    app.run()