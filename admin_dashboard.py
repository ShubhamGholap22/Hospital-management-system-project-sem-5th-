
"""
Hospital Management System - Admin Dashboard
Admin page after login with staff management functionality
"""

import tkinter as tk
from tkinter import ttk, messagebox
import mysql.connector
from mysql.connector import Error
import subprocess
import sys

class AdminDashboard:
    def __init__(self, root, admin_username):
        self.root = root
        self.admin_username = admin_username
        self.root.title("Hospital Management System - Admin Dashboard")
        self.root.geometry("1200x700")
        self.root.configure(bg='#2c3e50')
        
        # Create main frame
        self.main_frame = tk.Frame(root, bg='#2c3e50')
        self.main_frame.pack(fill=tk.BOTH, expand=True, padx=20, pady=20)
        
        self.create_header()
        self.create_notebook()
        

    def create_header(self):
        """Create header with admin info and logout"""
        header_frame = tk.Frame(self.main_frame, bg='#34495e', height=80)
        header_frame.pack(fill=tk.X, pady=(0, 20))
        header_frame.pack_propagate(False)
        
        # Title
        title_label = tk.Label(header_frame, text="ADMIN DASHBOARD", 
                              font=('Arial', 24, 'bold'), fg='white', bg='#34495e')
        title_label.pack(side=tk.LEFT, padx=20, pady=20)
        
        # Admin info and logout
        info_frame = tk.Frame(header_frame, bg='#34495e')
        info_frame.pack(side=tk.RIGHT, padx=20, pady=10)
        
        # Admin welcome message
        admin_label = tk.Label(info_frame, text=f"Welcome, {self.admin_username}", 
                              font=('Arial', 11), fg='#bdc3c7', bg='#34495e')
        admin_label.pack(side=tk.TOP)
        
        # Logout button (below welcome message)
        logout_btn = tk.Button(info_frame, text="🚪 LOGOUT", command=self.logout,
                              bg='#e74c3c', fg='white', font=('Arial', 12, 'bold'),
                              padx=25, pady=8, relief=tk.RAISED, bd=2)
        logout_btn.pack(side=tk.TOP, pady=(8, 0))
        
    def create_notebook(self):
        """Create tabbed interface"""
        style = ttk.Style()
        style.theme_use('clam')
        style.configure('TNotebook', background='#2c3e50')
        style.configure('TNotebook.Tab', background='#34495e', foreground='white', 
                       padding=[20, 10])
        style.map('TNotebook.Tab', background=[('selected', '#3498db')])
        
        self.notebook = ttk.Notebook(self.main_frame)
        self.notebook.pack(fill=tk.BOTH, expand=True)
        
        # Create tabs
        self.create_staff_registration_tab()
        self.create_staff_login_tab()
        self.create_staff_management_tab()
        
    def create_staff_registration_tab(self):
        """Staff Registration Tab"""
        reg_frame = tk.Frame(self.notebook, bg='#ecf0f1')
        self.notebook.add(reg_frame, text="Staff Registration")
        
        # Title
        title = tk.Label(reg_frame, text="Register New Staff Member", 
                        font=('Arial', 18, 'bold'), bg='#ecf0f1', fg='#2c3e50')
        title.pack(pady=20)
        
        # Form frame
        form_frame = tk.Frame(reg_frame, bg='#ecf0f1')
        form_frame.pack(pady=20)
        
        # Form fields
        fields = [
            ("Full Name:", "full_name"),
            ("Gender:", "gender"),
            ("Designation:", "designation"),
            ("Department:", "department"),
            ("Qualifications:", "qualifications"),
            ("Phone:", "phone"),
            ("Email:", "email"),
            ("License Number:", "license_number"),
            ("Username:", "username"),
            ("Password:", "password")
        ]
        
        self.reg_entries = {}
        
        for i, (label, field) in enumerate(fields):
            row = i // 2
            col = (i % 2) * 2
            
            tk.Label(form_frame, text=label, font=('Arial', 12), 
                    bg='#ecf0f1', fg='#2c3e50').grid(row=row, column=col, 
                    sticky='e', padx=(10, 5), pady=10)
            
            if field == "gender":
                self.reg_entries[field] = ttk.Combobox(form_frame, values=['Male', 'Female', 'Other'],
                                                      font=('Arial', 12), width=25)
            elif field == "password":
                self.reg_entries[field] = tk.Entry(form_frame, font=('Arial', 12), 
                                                  width=28, show='*')
            else:
                self.reg_entries[field] = tk.Entry(form_frame, font=('Arial', 12), width=28)
            
            self.reg_entries[field].grid(row=row, column=col+1, padx=(5, 10), pady=10)
        
        # Register button
        register_btn = tk.Button(form_frame, text="Register Staff", 
                               command=self.register_staff,
                               bg='#27ae60', fg='white', font=('Arial', 14, 'bold'),
                               padx=30, pady=10)
        register_btn.grid(row=len(fields)//2 + 1, column=0, columnspan=4, pady=20)
        
    def create_staff_management_tab(self):
        """Staff Management Tab"""
        mgmt_frame = tk.Frame(self.notebook, bg='#ecf0f1')
        self.notebook.add(mgmt_frame, text="Staff Management")
        
        # Title
        title = tk.Label(mgmt_frame, text="Registered Staff Members", 
                        font=('Arial', 18, 'bold'), bg='#ecf0f1', fg='#2c3e50')
        title.pack(pady=20)
        
        # Refresh button
        refresh_btn = tk.Button(mgmt_frame, text="Refresh List", 
                              command=self.load_staff_list,
                              bg='#3498db', fg='white', font=('Arial', 12, 'bold'),
                              padx=20, pady=5)
        refresh_btn.pack(pady=(0, 10))
        
        # Staff list frame
        list_frame = tk.Frame(mgmt_frame, bg='#ecf0f1')
        list_frame.pack(fill=tk.BOTH, expand=True, padx=20, pady=10)
        
        # Treeview for staff list
        columns = ('ID', 'Name', 'Gender', 'Designation', 'Department', 'Phone', 'Email', 'Username', 'Login Permitted')
        self.staff_tree = ttk.Treeview(list_frame, columns=columns, show='headings', height=12)
        
        # Configure columns
        for col in columns:
            self.staff_tree.heading(col, text=col)
            if col == 'Login Permitted':
                self.staff_tree.column(col, width=100, anchor='center')
            else:
                self.staff_tree.column(col, width=110, anchor='center')
        
        # Scrollbar (vertical only)
        v_scrollbar = ttk.Scrollbar(list_frame, orient=tk.VERTICAL, command=self.staff_tree.yview)
        self.staff_tree.configure(yscrollcommand=v_scrollbar.set)
        
        # Pack treeview and scrollbar
        self.staff_tree.pack(side=tk.LEFT, fill=tk.BOTH, expand=True)
        v_scrollbar.pack(side=tk.RIGHT, fill=tk.Y)
        
        # Permission control buttons
        btn_frame = tk.Frame(mgmt_frame, bg='#ecf0f1')
        btn_frame.pack(pady=10)
        
        grant_btn = tk.Button(btn_frame, text="Grant Login Permission", 
                            command=self.grant_permission,
                            bg='#27ae60', fg='white', font=('Arial', 12, 'bold'),
                            padx=20, pady=5)
        grant_btn.pack(side=tk.LEFT, padx=10)
        
        revoke_btn = tk.Button(btn_frame, text="Revoke Login Permission", 
                             command=self.revoke_permission,
                             bg='#e74c3c', fg='white', font=('Arial', 12, 'bold'),
                             padx=20, pady=5)
        revoke_btn.pack(side=tk.LEFT, padx=10)
        
        # Load staff list
        self.load_staff_list()
        
    def create_staff_login_tab(self):
        """Staff Login Tab"""
        login_frame = tk.Frame(self.notebook, bg='#ecf0f1')
        self.notebook.add(login_frame, text="Staff Login")
        
        # Title
        title = tk.Label(login_frame, text="Staff Login Portal", 
                        font=('Arial', 18, 'bold'), bg='#ecf0f1', fg='#2c3e50')
        title.pack(pady=50)
        
        # Login form
        form_frame = tk.Frame(login_frame, bg='#ecf0f1')
        form_frame.pack(pady=20)
        
        tk.Label(form_frame, text="Username:", font=('Arial', 14), 
                bg='#ecf0f1', fg='#2c3e50').grid(row=0, column=0, sticky='e', padx=10, pady=20)
        self.staff_username = tk.Entry(form_frame, font=('Arial', 14), width=25)
        self.staff_username.grid(row=0, column=1, padx=10, pady=20)
        
        tk.Label(form_frame, text="Password:", font=('Arial', 14), 
                bg='#ecf0f1', fg='#2c3e50').grid(row=1, column=0, sticky='e', padx=10, pady=20)
        self.staff_password = tk.Entry(form_frame, font=('Arial', 14), width=25, show='*')
        self.staff_password.grid(row=1, column=1, padx=10, pady=20)
        
        # Login button
        login_btn = tk.Button(form_frame, text="Login as Staff", 
                            command=self.staff_login,
                            bg='#3498db', fg='white', font=('Arial', 14, 'bold'),
                            padx=30, pady=10)
        login_btn.grid(row=2, column=0, columnspan=2, pady=30)
        
    def register_staff(self):
        """Register new staff member"""
        try:
            # Validate fields
            required_fields = ['full_name', 'gender', 'designation', 'department', 
                             'qualifications', 'phone', 'email', 'license_number', 
                             'username', 'password']
            
            for field in required_fields:
                if not self.reg_entries[field].get().strip():
                    messagebox.showerror("Error", f"{field.replace('_', ' ').title()} is required!")
                    return
            
            # Connect to database
            connection = mysql.connector.connect(
                host='localhost',
                user='root',
                password='',
                database='hospital'
            )
            cursor = connection.cursor()
            
            # Insert staff
            insert_query = """
            INSERT INTO staff (full_name, gender, designation, department, qualifications, 
                             phone, email, license_number, username, password)
            VALUES (%s, %s, %s, %s, %s, %s, %s, %s, %s, %s)
            """
            
            values = tuple(self.reg_entries[field].get().strip() for field in required_fields)
            cursor.execute(insert_query, values)
            connection.commit()
            
            messagebox.showinfo("Success", "Staff member registered successfully!")
            
            # Clear form
            for entry in self.reg_entries.values():
                if hasattr(entry, 'delete'):
                    entry.delete(0, tk.END)
                else:
                    entry.set('')
            
            # Refresh staff list
            self.load_staff_list()
            
        except mysql.connector.IntegrityError:
            messagebox.showerror("Error", "Username already exists!")
        except Error as e:
            messagebox.showerror("Database Error", f"Error: {e}")
        finally:
            if connection.is_connected():
                cursor.close()
                connection.close()
    
    def load_staff_list(self):
        """Load staff list into treeview"""
        try:
            # Clear existing items
            for item in self.staff_tree.get_children():
                self.staff_tree.delete(item)
            
            # Connect to database
            connection = mysql.connector.connect(
                host='localhost',
                user='root',
                password='',
                database='hospital'
            )
            cursor = connection.cursor()
            
            # Fetch staff data
            cursor.execute("SELECT id, full_name, gender, designation, department, phone, email, username, login_permitted FROM staff ORDER BY id")
            staff_data = cursor.fetchall()
            
            # Insert data into treeview
            for staff in staff_data:
                # Convert boolean to readable text
                staff_list = list(staff)
                staff_list[8] = "Yes" if staff[8] else "No"
                self.staff_tree.insert('', tk.END, values=staff_list)
                
        except Error as e:
            messagebox.showerror("Database Error", f"Error loading staff: {e}")
        finally:
            if connection.is_connected():
                cursor.close()
                connection.close()
    
    def staff_login(self):
        """Handle staff login"""
        username = self.staff_username.get().strip()
        password = self.staff_password.get().strip()
        
        if not username or not password:
            messagebox.showerror("Error", "Please enter both username and password!")
            return
        
        try:
            # Connect to database
            connection = mysql.connector.connect(
                host='localhost',
                user='root',
                password='',
                database='hospital'
            )
            cursor = connection.cursor()
            
            # Verify staff credentials
            cursor.execute("SELECT id, full_name FROM staff WHERE username = %s AND password = %s", 
                          (username, password))
            staff = cursor.fetchone()
            
            if staff:
                messagebox.showinfo("Success", f"Welcome, {staff[1]}!")
                # Launch hospital management system
                self.launch_hospital_system()
            else:
                messagebox.showerror("Error", "Invalid username or password!")
                
        except Error as e:
            messagebox.showerror("Database Error", f"Error: {e}")
        finally:
            if connection.is_connected():
                cursor.close()
                connection.close()
    
    def grant_permission(self):
        """Grant login permission to selected staff"""
        selected = self.staff_tree.selection()
        if not selected:
            messagebox.showerror("Error", "Please select a staff member!")
            return
        
        staff_id = self.staff_tree.item(selected[0])['values'][0]
        staff_name = self.staff_tree.item(selected[0])['values'][1]
        
        if messagebox.askyesno("Confirm", f"Grant login permission to {staff_name}?"):
            try:
                connection = mysql.connector.connect(
                    host='localhost',
                    user='root',
                    password='',
                    database='hospital'
                )
                cursor = connection.cursor()
                
                cursor.execute("UPDATE staff SET login_permitted = TRUE WHERE id = %s", (staff_id,))
                connection.commit()
                
                messagebox.showinfo("Success", f"Login permission granted to {staff_name}!")
                self.load_staff_list()
                
            except Error as e:
                messagebox.showerror("Database Error", f"Error: {e}")
            finally:
                if connection.is_connected():
                    cursor.close()
                    connection.close()
    
    def revoke_permission(self):
        """Revoke login permission from selected staff"""
        selected = self.staff_tree.selection()
        if not selected:
            messagebox.showerror("Error", "Please select a staff member!")
            return
        
        staff_id = self.staff_tree.item(selected[0])['values'][0]
        staff_name = self.staff_tree.item(selected[0])['values'][1]
        
        if messagebox.askyesno("Confirm", f"Revoke login permission from {staff_name}?"):
            try:
                connection = mysql.connector.connect(
                    host='localhost',
                    user='root',
                    password='',
                    database='hospital'
                )
                cursor = connection.cursor()
                
                cursor.execute("UPDATE staff SET login_permitted = FALSE WHERE id = %s", (staff_id,))
                connection.commit()
                
                messagebox.showinfo("Success", f"Login permission revoked from {staff_name}!")
                self.load_staff_list()
                
            except Error as e:
                messagebox.showerror("Database Error", f"Error: {e}")
            finally:
                if connection.is_connected():
                    cursor.close()
                    connection.close()
    
    def launch_hospital_system(self):
        """Launch hospital management system"""
        try:
            subprocess.Popen([sys.executable, "hospital.py"])
        except Exception as e:
            messagebox.showerror("Error", f"Could not launch hospital system: {e}")
    
    def logout(self):
        """Logout and return to admin login"""
        if messagebox.askyesno("Logout", "Are you sure you want to logout?"):
            self.root.destroy()
            login_root = tk.Tk()
            AdminLogin(login_root)
            login_root.mainloop()

class AdminLogin:
    def __init__(self, root):
        self.root = root
        self.root.title("Hospital Management System - Admin Login")
        self.root.state('zoomed')
        self.root.configure(bg='#2c3e50')
        
        self.create_login_form()
    
    def create_login_form(self):
        """Create admin login form"""
        # Main frame
        main_frame = tk.Frame(self.root, bg='#2c3e50')
        main_frame.pack(fill=tk.BOTH, expand=True, padx=40, pady=40)
        
        # Title
        title = tk.Label(main_frame, text="HOSPITAL MANAGEMENT SYSTEM", 
                        font=('Arial', 20, 'bold'), fg='white', bg='#2c3e50')
        title.pack(pady=(0, 10))
        
        # Role description
        role_desc = tk.Label(main_frame, text="Admin can login anytime | Staff can login only if registered by admin", 
                            font=('Arial', 12), fg='#bdc3c7', bg='#2c3e50')
        role_desc.pack(pady=(0, 30))
        
        # Login form
        form_frame = tk.Frame(main_frame, bg='#34495e', relief=tk.RAISED, bd=2)
        form_frame.pack(fill=tk.BOTH, expand=True, padx=20, pady=20)
        
        # Form content
        content_frame = tk.Frame(form_frame, bg='#34495e')
        content_frame.pack(expand=True, pady=40)
        
        # Login type selection
        type_frame = tk.Frame(content_frame, bg='#3498db', relief=tk.RAISED, bd=1)
        type_frame.pack(fill='x', pady=(0, 20))
        
        tk.Label(type_frame, text="SELECT LOGIN TYPE", 
                font=('Arial', 12, 'bold'), fg='white', bg='#3498db').pack(pady=8)
        
        self.login_type = ttk.Combobox(type_frame, values=['Admin', 'Staff'], 
                                      font=('Arial', 12), width=20, state='readonly')
        self.login_type.set('Admin')
        self.login_type.pack(pady=(0, 8))
        self.login_type.bind('<<ComboboxSelected>>', self.on_login_type_change)
        
        # Username
        self.username_label = tk.Label(content_frame, text="Admin Username:", font=('Arial', 14), 
                                      fg='white', bg='#34495e')
        self.username_label.pack(pady=(20, 5))
        self.username_entry = tk.Entry(content_frame, font=('Arial', 14), width=25)
        self.username_entry.pack(pady=(0, 20))
        
        # Password
        self.password_label = tk.Label(content_frame, text="Admin Password:", font=('Arial', 14), 
                                      fg='white', bg='#34495e')
        self.password_label.pack(pady=(0, 5))
        self.password_entry = tk.Entry(content_frame, font=('Arial', 14), width=25, show='*')
        self.password_entry.pack(pady=(0, 30))
        
        # Login button
        self.login_btn = tk.Button(content_frame, text="Login as Administrator", command=self.unified_login,
                                  bg='#3498db', fg='white', font=('Arial', 14, 'bold'),
                                  padx=40, pady=10)
        self.login_btn.pack()
        
        # Bind Enter key
        self.root.bind('<Return>', lambda e: self.unified_login())
        
        # Focus on username
        self.username_entry.focus()
    
    def on_login_type_change(self, event):
        """Handle login type selection change"""
        login_type = self.login_type.get()
        if login_type == 'Admin':
            self.username_label.config(text="Admin Username:")
            self.password_label.config(text="Admin Password:")
            self.login_btn.config(text="Login as Administrator")
        else:
            self.username_label.config(text="Staff Username:")
            self.password_label.config(text="Staff Password:")
            self.login_btn.config(text="Login as Staff")
    
    def unified_login(self):
        """Handle both admin and staff login based on selection"""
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
                # Admin login
                cursor.execute("SELECT username FROM admin WHERE username = %s AND password = %s", 
                              (username, password))
                admin = cursor.fetchone()
                
                if admin:
                    self.root.destroy()
                    dashboard_root = tk.Tk()
                    AdminDashboard(dashboard_root, username)
                    dashboard_root.mainloop()
                else:
                    messagebox.showerror("Error", "Invalid admin credentials!")
                    self.password_entry.delete(0, tk.END)
            else:
                # Staff login
                cursor.execute("SELECT id, full_name, login_permitted FROM staff WHERE username = %s AND password = %s", 
                              (username, password))
                staff = cursor.fetchone()
                
                if staff:
                    if staff[2]:  # Check if login_permitted is True
                        messagebox.showinfo("Success", f"Welcome, {staff[1]}!")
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
    
    def admin_login(self):
        """Handle admin login"""
        username = self.username_entry.get().strip()
        password = self.password_entry.get().strip()
        
        if not username or not password:
            messagebox.showerror("Error", "Please enter both username and password!")
            return
        
        try:
            # Connect to database
            connection = mysql.connector.connect(
                host='localhost',
                user='root',
                password='',
                database='hospital'
            )
            cursor = connection.cursor()
            
            # Verify admin credentials
            cursor.execute("SELECT username FROM admin WHERE username = %s AND password = %s", 
                          (username, password))
            admin = cursor.fetchone()
            
            if admin:
                # Close login window
                self.root.destroy()
                # Open admin dashboard
                dashboard_root = tk.Tk()
                AdminDashboard(dashboard_root, username)
                dashboard_root.mainloop()
            else:
                messagebox.showerror("Error", "Invalid admin credentials!")
                self.password_entry.delete(0, tk.END)
                
        except Error as e:
            messagebox.showerror("Database Error", f"Error: {e}")
        finally:
            if connection.is_connected():
                cursor.close()
                connection.close()

def main():
    root = tk.Tk()
    app = AdminLogin(root)
    root.mainloop()

if __name__ == "__main__":
    main()