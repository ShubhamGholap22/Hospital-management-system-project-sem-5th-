import tkinter as tk
from tkinter import ttk, messagebox
import mysql.connector
import os
from PIL import Image, ImageTk
import sys

class HospitalManagementSystem:
    def __init__(self):
        self.root = tk.Tk()
        self.setup_database()
        self.setup_window()
        self.setup_styles()
        self.create_interface()
        
    def setup_database(self):
        """Initialize database connection"""
        try:
            # Connect without specifying database first
            self.db = mysql.connector.connect(
                host="localhost",
                user="root",
                password=""
            )
            self.cursor = self.db.cursor()
            
            # Create database and tables
            self.cursor.execute("CREATE DATABASE IF NOT EXISTS hospital")
            self.cursor.execute("USE hospital")
            
            # Create staff table
            self.cursor.execute("""
                CREATE TABLE IF NOT EXISTS staff (
                    id INT AUTO_INCREMENT PRIMARY KEY,
                    full_name VARCHAR(100) NOT NULL,
                    gender ENUM('Male', 'Female', 'Other') NOT NULL,
                    designation VARCHAR(100) NOT NULL,
                    department VARCHAR(100) NOT NULL,
                    qualifications TEXT NOT NULL,
                    phone VARCHAR(15) NOT NULL,
                    email VARCHAR(100) NOT NULL,
                    license_number VARCHAR(50) NOT NULL,
                    username VARCHAR(50) UNIQUE NOT NULL,
                    password VARCHAR(100) NOT NULL,
                    login_permitted BOOLEAN DEFAULT FALSE
                )
            """)
            
            # Add login_permitted column if it doesn't exist (for existing databases)
            try:
                self.cursor.execute("ALTER TABLE staff ADD COLUMN login_permitted BOOLEAN DEFAULT FALSE")
                self.db.commit()
            except mysql.connector.Error:
                pass  # Column already exists
            
            # Create admin table
            self.cursor.execute("""
                CREATE TABLE IF NOT EXISTS admin (
                    id INT AUTO_INCREMENT PRIMARY KEY,
                    username VARCHAR(50) UNIQUE NOT NULL,
                    password VARCHAR(100) NOT NULL
                )
            """)
            
            # Insert default admin if not exists
            self.cursor.execute("SELECT COUNT(*) FROM admin WHERE username = 'admin'")
            if self.cursor.fetchone()[0] == 0:
                self.cursor.execute("INSERT INTO admin (username, password) VALUES ('admin', 'admin123')")
            
            self.db.commit()
            
        except mysql.connector.Error as e:
            messagebox.showerror("Database Error", f"Failed to setup database: {e}")
            
    def setup_window(self):
        """Configure main window"""
        self.root.title("Hospital Management System")
        self.root.geometry("900x700")
        self.root.state('normal')
        self.root.resizable(False, False)
        self.root.configure(bg="#2c3e50")
        
        # Load background image
        self.bg_photo = None
        bg_paths = ["hosp.jpg", "hospital.jpg", "background.jpg"]
        
        for bg_path in bg_paths:
            try:
                if os.path.exists(bg_path):
                    bg_image = Image.open(bg_path)
                    bg_image = bg_image.resize((900, 700), Image.Resampling.LANCZOS)
                    self.bg_photo = ImageTk.PhotoImage(bg_image)
                    
                    bg_label = tk.Label(self.root, image=self.bg_photo)
                    bg_label.place(x=0, y=0, relwidth=1, relheight=1)
                    break
            except Exception as e:
                continue
        
        if not self.bg_photo:
            # Create gradient background if no image found
            self.root.configure(bg="#34495e")
            
    def setup_styles(self):
        """Configure modern styling"""
        self.style = ttk.Style()
        self.style.theme_use("clam")
        
        # Modern color scheme
        colors = {
            'primary': '#2c3e50',
            'secondary': '#3498db',
            'success': '#27ae60',
            'danger': '#e74c3c',
            'light': '#ecf0f1',
            'dark': '#34495e'
        }
        
        # Notebook styling
        self.style.configure("Modern.TNotebook", 
                           background="#ecf0f1", 
                           borderwidth=0,
                           tabmargins=[2, 5, 2, 0])
        
        self.style.configure("Modern.TNotebook.Tab",
                           font=("Segoe UI", 11, "bold"),
                           padding=[20, 12],
                           background=colors['primary'],
                           foreground="white",
                           borderwidth=0)
        
        self.style.map("Modern.TNotebook.Tab",
                      background=[("selected", colors['secondary'])],
                      foreground=[("selected", "white")])
        
        # Label styling
        self.style.configure("Modern.TLabel",
                           background="#ecf0f1",
                           foreground=colors['dark'],
                           font=("Segoe UI", 10))
        
        self.style.configure("Title.TLabel",
                           background="#ecf0f1",
                           foreground=colors['primary'],
                           font=("Segoe UI", 16, "bold"))
        
        # Button styling
        self.style.configure("Modern.TButton",
                           font=("Segoe UI", 10, "bold"),
                           padding=[15, 8],
                           background=colors['secondary'],
                           foreground="white",
                           borderwidth=0,
                           focuscolor="none")
        
        self.style.map("Modern.TButton",
                      background=[("active", colors['success'])],
                      relief=[("pressed", "flat"), ("!pressed", "flat")])
        
        # Entry styling
        self.style.configure("Modern.TEntry",
                           font=("Segoe UI", 10),
                           padding=8,
                           borderwidth=1,
                           relief="solid")
        
        # Combobox styling
        self.style.configure("Modern.TCombobox",
                           font=("Segoe UI", 10),
                           padding=8,
                           borderwidth=1,
                           relief="solid")
        
    def create_interface(self):
        """Create the main interface"""
        # Main container with padding
        main_container = tk.Frame(self.root, bg="#ecf0f1")
        main_container.pack(fill="both", expand=True, padx=40, pady=30)
        
        # Title
        title_label = ttk.Label(main_container, 
                               text="Hospital Management System",
                               style="Title.TLabel")
        title_label.pack(pady=(0, 20))
        
        # Notebook
        self.notebook = ttk.Notebook(main_container, style="Modern.TNotebook")
        
        # Create tabs
        self.create_registration_tab()
        self.create_login_tab()
        self.create_admin_tab()
        
        self.notebook.pack(fill="both", expand=True)
        
    def create_registration_tab(self):
        """Create staff registration tab"""
        reg_frame = tk.Frame(self.notebook, bg="#ecf0f1")
        self.notebook.add(reg_frame, text="Staff Registration")
        
        # Scrollable frame
        canvas = tk.Canvas(reg_frame, bg="#ecf0f1", highlightthickness=0)
        scrollbar = ttk.Scrollbar(reg_frame, orient="vertical", command=canvas.yview)
        scrollable_frame = tk.Frame(canvas, bg="#ecf0f1")
        
        scrollable_frame.bind(
            "<Configure>",
            lambda e: canvas.configure(scrollregion=canvas.bbox("all"))
        )
        
        canvas.create_window((0, 0), window=scrollable_frame, anchor="nw")
        canvas.configure(yscrollcommand=scrollbar.set)
        
        # Form container
        form_frame = tk.Frame(scrollable_frame, bg="#ecf0f1")
        form_frame.pack(padx=50, pady=30, fill="both", expand=True)
        
        # Form fields
        self.fields = [
            "Full Name", "Gender", "Designation", "Department",
            "Qualifications", "Phone", "Email", "Medical License Number",
            "Username", "Password"
        ]
        
        self.entries = []
        
        for i, field in enumerate(self.fields):
            # Field container
            field_frame = tk.Frame(form_frame, bg="#ecf0f1")
            field_frame.pack(fill="x", pady=8)
            
            # Label
            label = ttk.Label(field_frame, text=f"{field}:", style="Modern.TLabel")
            label.pack(anchor="w", pady=(0, 5))
            
            # Input field
            if field == "Gender":
                entry = ttk.Combobox(field_frame, 
                                   values=["Male", "Female", "Other"],
                                   state="readonly",
                                   style="Modern.TCombobox")
            elif field == "Password":
                entry = tk.Entry(field_frame, 
                               show="*",
                               font=("Segoe UI", 10),
                               bg="white",
                               fg="#2c3e50",
                               relief="solid",
                               borderwidth=1,
                               highlightthickness=2,
                               highlightcolor="#3498db")
            else:
                entry = tk.Entry(field_frame,
                               font=("Segoe UI", 10),
                               bg="white",
                               fg="#2c3e50",
                               relief="solid",
                               borderwidth=1,
                               highlightthickness=2,
                               highlightcolor="#3498db")
            
            entry.pack(fill="x", ipady=8)
            self.entries.append(entry)
        
        # Register button
        btn_frame = tk.Frame(form_frame, bg="#ecf0f1")
        btn_frame.pack(pady=20)
        
        register_btn = ttk.Button(btn_frame,
                                text="Register Staff",
                                command=self.register_staff,
                                style="Modern.TButton")
        register_btn.pack()
        
        canvas.pack(side="left", fill="both", expand=True)
        scrollbar.pack(side="right", fill="y")
        
    def create_login_tab(self):
        """Create staff login tab"""
        login_frame = tk.Frame(self.notebook, bg="#ecf0f1")
        self.notebook.add(login_frame, text="Staff Login")
        
        # Center container
        center_frame = tk.Frame(login_frame, bg="#ecf0f1")
        center_frame.pack(expand=True, fill="both")
        
        # Login form
        form_frame = tk.Frame(center_frame, bg="#ecf0f1")
        form_frame.pack(expand=True)
        
        # Username
        ttk.Label(form_frame, text="Username:", style="Modern.TLabel").pack(pady=(20, 5))
        self.staff_username = tk.Entry(form_frame,
                                     font=("Segoe UI", 12),
                                     bg="white",
                                     fg="#2c3e50",
                                     relief="solid",
                                     borderwidth=1,
                                     highlightthickness=2,
                                     highlightcolor="#3498db",
                                     width=25)
        self.staff_username.pack(ipady=10, pady=(0, 15))
        
        # Password
        ttk.Label(form_frame, text="Password:", style="Modern.TLabel").pack(pady=(0, 5))
        self.staff_password = tk.Entry(form_frame,
                                     show="*",
                                     font=("Segoe UI", 12),
                                     bg="white",
                                     fg="#2c3e50",
                                     relief="solid",
                                     borderwidth=1,
                                     highlightthickness=2,
                                     highlightcolor="#3498db",
                                     width=25)
        self.staff_password.pack(ipady=10, pady=(0, 20))
        
        # Login button
        login_btn = ttk.Button(form_frame,
                             text="Login",
                             command=self.staff_login,
                             style="Modern.TButton")
        login_btn.pack()
        
    def create_admin_tab(self):
        """Create admin login tab"""
        self.admin_frame = tk.Frame(self.notebook, bg="#ecf0f1")
        self.notebook.add(self.admin_frame, text="Admin Panel")
        
        self.show_admin_login()
        
    def show_admin_login(self):
        """Show admin login form"""
        for widget in self.admin_frame.winfo_children():
            widget.destroy()
            
        # Center container
        center_frame = tk.Frame(self.admin_frame, bg="#ecf0f1")
        center_frame.pack(expand=True, fill="both")
        
        # Login form
        form_frame = tk.Frame(center_frame, bg="#ecf0f1")
        form_frame.pack(expand=True)
        
        # Username
        ttk.Label(form_frame, text="Admin Username:", style="Modern.TLabel").pack(pady=(20, 5))
        self.admin_username = tk.Entry(form_frame,
                                     font=("Segoe UI", 12),
                                     bg="white",
                                     fg="#2c3e50",
                                     relief="solid",
                                     borderwidth=1,
                                     highlightthickness=2,
                                     highlightcolor="#3498db",
                                     width=25)
        self.admin_username.pack(ipady=10, pady=(0, 15))
        
        # Password
        ttk.Label(form_frame, text="Admin Password:", style="Modern.TLabel").pack(pady=(0, 5))
        self.admin_password = tk.Entry(form_frame,
                                     show="*",
                                     font=("Segoe UI", 12),
                                     bg="white",
                                     fg="#2c3e50",
                                     relief="solid",
                                     borderwidth=1,
                                     highlightthickness=2,
                                     highlightcolor="#3498db",
                                     width=25)
        self.admin_password.pack(ipady=10, pady=(0, 20))
        
        # Login button
        login_btn = ttk.Button(form_frame,
                             text="Admin Login",
                             command=self.admin_login,
                             style="Modern.TButton")
        login_btn.pack()
        
    def register_staff(self):
        """Handle staff registration"""
        data = []
        for entry in self.entries:
            value = entry.get().strip()
            data.append(value)
            
        if "" in data:
            messagebox.showerror("Error", "All fields are required")
            return
            
        try:
            self.cursor.execute("""
                INSERT INTO staff (full_name, gender, designation, department, qualifications,
                phone, email, license_number, username, password, login_permitted)
                VALUES (%s, %s, %s, %s, %s, %s, %s, %s, %s, %s, FALSE)
            """, data)
            self.db.commit()
            messagebox.showinfo("Success", "Staff registered successfully!")
            
            # Clear form
            for entry in self.entries:
                if isinstance(entry, ttk.Combobox):
                    entry.set("")
                else:
                    entry.delete(0, tk.END)
                    
        except mysql.connector.IntegrityError:
            messagebox.showerror("Error", "Username already exists")
        except mysql.connector.Error as e:
            messagebox.showerror("Database Error", f"Registration failed: {e}")
            
    def staff_login(self):
        """Handle staff login"""
        username = self.staff_username.get().strip()
        password = self.staff_password.get().strip()
        
        if not username or not password:
            messagebox.showerror("Error", "Please enter both username and password")
            return
            
        try:
            self.cursor.execute("SELECT full_name, login_permitted FROM staff WHERE username=%s AND password=%s", 
                              (username, password))
            result = self.cursor.fetchone()
            if result:
                if result[1]:  # Check if login_permitted is True
                    messagebox.showinfo("Login Success", f"Welcome {result[0]}!")
                    self.root.destroy()
                    import subprocess
                    try:
                        subprocess.Popen(["python", "hospital.py"])
                    except Exception as e:
                        print(f"Could not launch hospital.py: {e}")
                else:
                    messagebox.showerror("Access Denied", "Login permission not granted by administrator!")
            else:
                messagebox.showerror("Login Failed", "Invalid credentials")
        except mysql.connector.Error as e:
            messagebox.showerror("Database Error", f"Login failed: {e}")
            
    def admin_login(self):
        """Handle admin login"""
        username = self.admin_username.get().strip()
        password = self.admin_password.get().strip()
        
        if not username or not password:
            messagebox.showerror("Error", "Please enter both username and password")
            return
            
        try:
            self.cursor.execute("SELECT * FROM admin WHERE username=%s AND password=%s", 
                              (username, password))
            if self.cursor.fetchone():
                messagebox.showinfo("Login Success", f"Welcome Admin {username}!")
                self.root.destroy()
                import subprocess
                try:
                    subprocess.Popen(["python", "admin_dashboard.py", username])
                except Exception as e:
                    print(f"Could not launch admin dashboard: {e}")
            else:
                messagebox.showerror("Login Failed", "Invalid admin credentials")
        except mysql.connector.Error as e:
            messagebox.showerror("Database Error", f"Login failed: {e}")
            

        
    def run(self):
        """Start the application"""
        self.root.mainloop()

if __name__ == "__main__":
    app = HospitalManagementSystem()
    app.run()