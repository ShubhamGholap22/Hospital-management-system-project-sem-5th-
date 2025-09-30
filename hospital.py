from tkinter import *
from tkinter import ttk, messagebox
import mysql.connector


class Hospital:
    def __init__(self, root):
        self.root = root
        self.root.title("Hospital Management System")
        self.root.state("zoomed")  # Maximize window
        self.root.configure(bg="#f8f9fa")
        
        # Configure modern styles
        self.setup_styles()

        # ================= Variables =================
        self.patientid = StringVar()
        self.nameoftablet = StringVar()
        self.dose = StringVar()
        self.numberoftablets = StringVar()
        self.lot = StringVar()
        self.issuedate = StringVar()
        self.expdate = StringVar()
        self.dailydose = StringVar()
        self.storage = StringVar()
        self.nhsnumber = StringVar()
        self.patientname = StringVar()
        self.dob = StringVar()
        self.patientaddress = StringVar()
        self.sideeffects = StringVar()
        self.bloodpressure = StringVar()
        self.medication = StringVar()

        # ================= Title =================
        title_frame = Frame(self.root, bg="#2c3e50", height=80)
        title_frame.pack(side=TOP, fill=X)
        title_frame.pack_propagate(False)
        
        title = Label(title_frame, text="🏥 HOSPITAL MANAGEMENT SYSTEM", 
                     font=("Segoe UI", 32, "bold"),
                     bg="#2c3e50", fg="#ecf0f1", pady=20)
        title.pack(expand=True)
        
        # Subtitle
        subtitle = Label(title_frame, text="Advanced Patient Care & Medical Records Management",
                        font=("Segoe UI", 12), bg="#2c3e50", fg="#bdc3c7")
        subtitle.pack()

        # ================= Scrollable Main Container =================
        # Create canvas and scrollbar for main content
        main_canvas = Canvas(self.root, bg="#f8f9fa", highlightthickness=0)
        main_scrollbar = ttk.Scrollbar(self.root, orient="vertical", command=main_canvas.yview)
        main_container = Frame(main_canvas, bg="#f8f9fa")
        
        # Configure scrolling
        main_container.bind(
            "<Configure>",
            lambda e: main_canvas.configure(scrollregion=main_canvas.bbox("all"))
        )
        
        main_canvas.create_window((0, 0), window=main_container, anchor="nw")
        main_canvas.configure(yscrollcommand=main_scrollbar.set)
        
        # Pack canvas and scrollbar
        main_canvas.pack(side=LEFT, fill=BOTH, expand=True)
        main_scrollbar.pack(side=RIGHT, fill=Y)
        
        # Configure canvas width to prevent horizontal scrolling
        def configure_canvas_width(event):
            canvas_width = event.width
            main_canvas.itemconfig(main_canvas.find_all()[0], width=canvas_width)
        main_canvas.bind('<Configure>', configure_canvas_width)
        
        # Bind mousewheel to canvas
        def _on_mousewheel(event):
            main_canvas.yview_scroll(int(-1*(event.delta/120)), "units")
        main_canvas.bind_all("<MouseWheel>", _on_mousewheel)
        
        # Data entry section
        data_label = Label(main_container, text="📋 Patient Information", 
                          font=("Segoe UI", 18, "bold"), bg="#f8f9fa", fg="#2c3e50")
        data_label.pack(anchor="w", pady=(0, 10))
        
        DataFrame = Frame(main_container, bg="#ffffff", relief="solid", bd=1)
        DataFrame.pack(fill=X, pady=(0, 20))
        
        # Add padding inside the frame
        inner_frame = Frame(DataFrame, bg="#ffffff")
        inner_frame.pack(fill=BOTH, expand=True, padx=30, pady=20)

        for i in range(8):  # rows
            inner_frame.rowconfigure(i, weight=1)
        for j in range(4):  # columns
            inner_frame.columnconfigure(j, weight=1)

        # Row 0
        Label(inner_frame, text="👤 Patient ID:", font=("Segoe UI", 11, "bold"), bg="#ffffff", fg="#34495e").grid(row=0, column=0, sticky="w", padx=10, pady=8)
        patient_id_entry = self.create_modern_entry(inner_frame, self.patientid, 0, 1)
        
        # Add Enter key binding to Patient ID field to auto-fetch data
        def on_patient_id_enter(event):
            if self.patientid.get().strip():
                self.fetch_patient_by_id()
        patient_id_entry.bind('<Return>', on_patient_id_enter)

        Label(inner_frame, text="💊 Tablet Name:", font=("Segoe UI", 11, "bold"), bg="#ffffff", fg="#34495e").grid(row=0, column=2, sticky="w", padx=10, pady=8)
        self.create_modern_entry(inner_frame, self.nameoftablet, 0, 3)

        # Row 1
        Label(inner_frame, text="⚖️ Dose:", font=("Segoe UI", 11, "bold"), bg="#ffffff", fg="#34495e").grid(row=1, column=0, sticky="w", padx=10, pady=8)
        self.create_modern_entry(inner_frame, self.dose, 1, 1)

        Label(inner_frame, text="🔢 No. of Tablets:", font=("Segoe UI", 11, "bold"), bg="#ffffff", fg="#34495e").grid(row=1, column=2, sticky="w", padx=10, pady=8)
        self.create_modern_entry(inner_frame, self.numberoftablets, 1, 3)

        # Row 2
        Label(inner_frame, text="📦 Lot:", font=("Segoe UI", 11, "bold"), bg="#ffffff", fg="#34495e").grid(row=2, column=0, sticky="w", padx=10, pady=8)
        self.create_modern_entry(inner_frame, self.lot, 2, 1)

        Label(inner_frame, text="📅 Issue Date:", font=("Segoe UI", 11, "bold"), bg="#ffffff", fg="#34495e").grid(row=2, column=2, sticky="w", padx=10, pady=8)
        self.create_modern_entry(inner_frame, self.issuedate, 2, 3)

        # Row 3
        Label(inner_frame, text="⏰ Exp Date:", font=("Segoe UI", 11, "bold"), bg="#ffffff", fg="#34495e").grid(row=3, column=0, sticky="w", padx=10, pady=8)
        self.create_modern_entry(inner_frame, self.expdate, 3, 1)

        Label(inner_frame, text="📊 Daily Dose:", font=("Segoe UI", 11, "bold"), bg="#ffffff", fg="#34495e").grid(row=3, column=2, sticky="w", padx=10, pady=8)
        self.create_modern_entry(inner_frame, self.dailydose, 3, 3)

        # Row 4
        Label(inner_frame, text="🏪 Storage:", font=("Segoe UI", 11, "bold"), bg="#ffffff", fg="#34495e").grid(row=4, column=0, sticky="w", padx=10, pady=8)
        self.create_modern_entry(inner_frame, self.storage, 4, 1)

        Label(inner_frame, text="🆔 NHS Number:", font=("Segoe UI", 11, "bold"), bg="#ffffff", fg="#34495e").grid(row=4, column=2, sticky="w", padx=10, pady=8)
        self.create_modern_entry(inner_frame, self.nhsnumber, 4, 3)

        # Row 5
        Label(inner_frame, text="👨‍⚕️ Patient Name:", font=("Segoe UI", 11, "bold"), bg="#ffffff", fg="#34495e").grid(row=5, column=0, sticky="w", padx=10, pady=8)
        self.create_modern_entry(inner_frame, self.patientname, 5, 1)

        Label(inner_frame, text="🎂 DOB:", font=("Segoe UI", 11, "bold"), bg="#ffffff", fg="#34495e").grid(row=5, column=2, sticky="w", padx=10, pady=8)
        self.create_modern_entry(inner_frame, self.dob, 5, 3)

        # Row 6
        Label(inner_frame, text="🏠 Address:", font=("Segoe UI", 11, "bold"), bg="#ffffff", fg="#34495e").grid(row=6, column=0, sticky="w", padx=10, pady=8)
        self.create_modern_entry(inner_frame, self.patientaddress, 6, 1)

        Label(inner_frame, text="⚠️ Side Effects:", font=("Segoe UI", 11, "bold"), bg="#ffffff", fg="#34495e").grid(row=6, column=2, sticky="w", padx=10, pady=8)
        self.create_modern_entry(inner_frame, self.sideeffects, 6, 3)

        # Row 7
        Label(inner_frame, text="🩺 Blood Pressure:", font=("Segoe UI", 11, "bold"), bg="#ffffff", fg="#34495e").grid(row=7, column=0, sticky="w", padx=10, pady=8)
        self.create_modern_entry(inner_frame, self.bloodpressure, 7, 1)

        Label(inner_frame, text="💉 Medication:", font=("Segoe UI", 11, "bold"), bg="#ffffff", fg="#34495e").grid(row=7, column=2, sticky="w", padx=10, pady=8)
        self.create_modern_entry(inner_frame, self.medication, 7, 3)
        
        # Action buttons for patient information
        action_frame = Frame(DataFrame, bg="#ffffff")
        action_frame.pack(pady=(0, 20))
        
        # Create buttons in a grid layout
        buttons_data = [
            ("💾 Save", "#27ae60", self.insert_data),
            ("✏️ Update", "#3498db", self.update_data),
            ("🗑️ Delete", "#e74c3c", self.delete_data),
            ("📋 Show Prescription", "#9b59b6", self.show_prescription_details),
            ("🧹 Clear", "#f39c12", self.clear),
            ("🚪 Exit", "#95a5a6", self.iExit)
        ]
        
        for i, (text, color, command) in enumerate(buttons_data):
            row = i // 3
            col = i % 3
            
            btn = Button(action_frame, text=text, font=("Segoe UI", 10, "bold"), 
                        bg=color, fg="white", relief="flat", bd=0,
                        padx=15, pady=8, cursor="hand2", command=command, width=18)
            btn.grid(row=row, column=col, padx=5, pady=5)
            
            # Add hover effects
            def create_hover_effect(button, original_color):
                def on_enter(event):
                    button.config(bg=self.darken_color(original_color))
                def on_leave(event):
                    button.config(bg=original_color)
                button.bind("<Enter>", on_enter)
                button.bind("<Leave>", on_leave)
            
            create_hover_effect(btn, color)

        # ================= Prescription Section =================
        prescription_section = Frame(main_container, bg="#ffffff", relief="solid", bd=1)
        prescription_section.pack(fill=X, pady=(0, 20))
        
        prescription_header = Label(prescription_section, text="📋 Prescription Details", 
                                  font=("Segoe UI", 14, "bold"), bg="#ffffff", fg="#2c3e50")
        prescription_header.pack(pady=(15, 10))
        
        text_container = Frame(prescription_section, bg="#ffffff")
        text_container.pack(fill=BOTH, expand=True, padx=20, pady=(0, 20))
        
        # Create scrollbar for prescription text
        prescription_scrollbar = ttk.Scrollbar(text_container, orient="vertical")
        
        self.prescription_text = Text(text_container, height=8, font=("Segoe UI", 11), 
                                    bg="#f8f9fa", fg="#2c3e50", relief="solid", bd=1,
                                    wrap=WORD, padx=15, pady=15,
                                    yscrollcommand=prescription_scrollbar.set)
        
        prescription_scrollbar.config(command=self.prescription_text.yview)
        
        # Pack text widget and scrollbar
        self.prescription_text.pack(side=LEFT, fill=BOTH, expand=True)
        prescription_scrollbar.pack(side=RIGHT, fill=Y)
        
        self.prescription_text.insert(END, "Select a patient record to view prescription details...")
        self.prescription_text.config(state=DISABLED)

        # ================= Table =================
        table_label = Label(main_container, text="📊 Patient Records", 
                           font=("Segoe UI", 18, "bold"), bg="#f8f9fa", fg="#2c3e50")
        table_label.pack(anchor="w", pady=(0, 10))
        
        DetailsFrame = Frame(main_container, bg="#ffffff", relief="solid", bd=1)
        DetailsFrame.pack(fill=BOTH, expand=True)
        
        # Table container with padding
        table_container = Frame(DetailsFrame, bg="#ffffff")
        table_container.pack(fill=BOTH, expand=True, padx=20, pady=20)
        
        # Scrollbar (only vertical)
        v_scrollbar = ttk.Scrollbar(table_container, orient="vertical")
        
        self.hospital_table = ttk.Treeview(table_container,
                                           columns=("patientid", "nameoftablet", "dose", "numberoftablets", "lot", "issuedate",
                                                    "expdate", "dailydose", "storage", "nhsnumber", "patientname", "dob",
                                                    "patientaddress", "sideeffects", "bloodpressure", "medication"),
                                           show="headings",
                                           yscrollcommand=v_scrollbar.set)
        
        v_scrollbar.config(command=self.hospital_table.yview)
        
        # Column headers with icons
        headers = ["👤 Patient ID", "💊 Tablet", "⚖️ Dose", "🔢 Tablets", "📦 Lot", "📅 Issue Date",
                  "⏰ Exp Date", "📊 Daily Dose", "🏪 Storage", "🆔 NHS", "👨‍⚕️ Name", "🎂 DOB",
                  "🏠 Address", "⚠️ Side Effects", "🩺 BP", "💉 Medication"]
        
        for i, col in enumerate(self.hospital_table["columns"]):
            self.hospital_table.heading(col, text=headers[i])
            self.hospital_table.column(col, width=120, anchor=CENTER)
        
        # Pack table and scrollbar
        self.hospital_table.pack(side=LEFT, fill=BOTH, expand=True)
        v_scrollbar.pack(side=RIGHT, fill=Y)
        
        self.hospital_table.bind("<ButtonRelease-1>", self.on_table_select)
        self.hospital_table.bind("<Double-1>", self.load_selected_record)

        self.fetch_data()

    def setup_styles(self):
        """Configure modern ttk styles"""
        style = ttk.Style()
        style.theme_use('clam')
        
        # Configure treeview style
        style.configure("Treeview", background="#ffffff", foreground="#2c3e50", 
                       fieldbackground="#ffffff", font=("Segoe UI", 10))
        style.configure("Treeview.Heading", background="#34495e", foreground="#ffffff", 
                       font=("Segoe UI", 10, "bold"))
        
    def create_modern_entry(self, parent, textvariable, row, col):
        """Create a modern styled entry widget"""
        entry = Entry(parent, textvariable=textvariable, font=("Segoe UI", 11), 
                     bg="#ffffff", fg="#2c3e50", relief="solid", bd=1,
                     highlightthickness=2, highlightcolor="#3498db",
                     insertbackground="#2c3e50")
        entry.grid(row=row, column=col, sticky="ew", padx=10, pady=8, ipady=8)
        
        # Add focus effects
        def on_focus_in(event):
            entry.config(highlightcolor="#3498db", highlightthickness=2)
        def on_focus_out(event):
            entry.config(highlightthickness=1)
            
        entry.bind("<FocusIn>", on_focus_in)
        entry.bind("<FocusOut>", on_focus_out)
        return entry
        
    def create_modern_button(self, parent, text, color, command):
        """Create a modern styled button with hover effects"""
        btn = Button(parent, text=text, font=("Segoe UI", 11, "bold"), 
                    bg=color, fg="white", relief="flat", bd=0,
                    padx=20, pady=12, cursor="hand2", command=command)
        btn.pack(pady=8, fill=X)
        
        # Hover effects
        def on_enter(event):
            btn.config(bg=self.darken_color(color))
        def on_leave(event):
            btn.config(bg=color)
            
        btn.bind("<Enter>", on_enter)
        btn.bind("<Leave>", on_leave)
        return btn
        
    def darken_color(self, color):
        """Darken a hex color for hover effect"""
        color_map = {
            "#27ae60": "#229954",
            "#3498db": "#2980b9", 
            "#e74c3c": "#c0392b",
            "#f39c12": "#e67e22",
            "#95a5a6": "#7f8c8d",
            "#9b59b6": "#8e44ad"
        }
        return color_map.get(color, color)
    
    def show_prescription_details(self):
        """Show prescription details for current form data"""
        # If only Patient ID is entered, try to fetch data from database
        if self.patientid.get().strip() and not self.patientname.get().strip():
            self.fetch_patient_by_id()
        
        # Check again after fetch attempt
        if not self.patientid.get().strip():
            messagebox.showwarning("No Data", "Please enter patient information or select a record from the table.")
            return
            
        self.prescription_text.config(state=NORMAL)
        self.prescription_text.delete("1.0", END)
        
        prescription = f"""
🏥 MEDICAL PRESCRIPTION
{'='*50}

👤 PATIENT INFORMATION:
   Patient ID: {self.patientid.get()}
   Name: {self.patientname.get()}
   Date of Birth: {self.dob.get()}
   Address: {self.patientaddress.get()}
   NHS Number: {self.nhsnumber.get()}

💊 MEDICATION DETAILS:
   Tablet Name: {self.nameoftablet.get()}
   Dosage: {self.dose.get()}
   Number of Tablets: {self.numberoftablets.get()}
   Daily Dose: {self.dailydose.get()}
   Lot Number: {self.lot.get()}

📅 DATES & STORAGE:
   Issue Date: {self.issuedate.get()}
   Expiry Date: {self.expdate.get()}
   Storage Instructions: {self.storage.get()}

⚕️ MEDICAL INFORMATION:
   Blood Pressure: {self.bloodpressure.get()}
   Current Medication: {self.medication.get()}
   Side Effects: {self.sideeffects.get()}

{'='*50}
📝 Generated by Hospital Management System
"""
        self.prescription_text.insert(END, prescription)
        self.prescription_text.config(state=DISABLED)
    
    def fetch_patient_by_id(self):
        """Fetch patient data by Patient ID and populate form"""
        patient_id = self.patientid.get().strip()
        if not patient_id:
            return
            
        try:
            conn = mysql.connector.connect(host="localhost", user="root", password="")
            cur = conn.cursor()
            cur.execute("USE hospital")
            cur.execute("SELECT * FROM prescription WHERE patientid = %s", (patient_id,))
            row = cur.fetchone()
            conn.close()
            
            if row and len(row) >= 16:
                # Populate all form fields with database data
                self.nameoftablet.set(row[2] if len(row) > 2 else "")
                self.dose.set(row[3] if len(row) > 3 else "")
                self.numberoftablets.set(row[4] if len(row) > 4 else "")
                self.lot.set(row[5] if len(row) > 5 else "")
                self.issuedate.set(row[6] if len(row) > 6 else "")
                self.expdate.set(row[7] if len(row) > 7 else "")
                self.dailydose.set(row[8] if len(row) > 8 else "")
                self.storage.set(row[9] if len(row) > 9 else "")
                self.nhsnumber.set(row[10] if len(row) > 10 else "")
                self.patientname.set(row[11] if len(row) > 11 else "")
                self.dob.set(row[12] if len(row) > 12 else "")
                self.patientaddress.set(row[13] if len(row) > 13 else "")
                self.sideeffects.set(row[14] if len(row) > 14 else "")
                self.bloodpressure.set(row[15] if len(row) > 15 else "")
                self.medication.set(row[16] if len(row) > 16 else "")
            else:
                messagebox.showwarning("Not Found", f"No patient found with ID: {patient_id}")
                
        except Exception as e:
            messagebox.showerror("Error", f"Error fetching patient data: {e}")
        
    def load_selected_record(self, event=""):
        """Load selected record into form fields"""
        cursor_row = self.hospital_table.focus()
        content = self.hospital_table.item(cursor_row)
        row = content["values"]
        if row:
            self.patientid.set(row[0])
            self.nameoftablet.set(row[1])
            self.dose.set(row[2])
            self.numberoftablets.set(row[3])
            self.lot.set(row[4])
            self.issuedate.set(row[5])
            self.expdate.set(row[6])
            self.dailydose.set(row[7])
            self.storage.set(row[8])
            self.nhsnumber.set(row[9])
            self.patientname.set(row[10])
            self.dob.set(row[11])
            self.patientaddress.set(row[12])
            self.sideeffects.set(row[13])
            self.bloodpressure.set(row[14])
            self.medication.set(row[15])

    # ================= Functions =================
    def insert_data(self):
        # Validate required fields
        if not self.patientid.get().strip():
            messagebox.showerror("Validation Error", "Patient ID is required!")
            return
        if not self.patientname.get().strip():
            messagebox.showerror("Validation Error", "Patient Name is required!")
            return
            
        try:
            # Create database connection
            conn = mysql.connector.connect(
                host="localhost",
                user="root",
                password="",
                autocommit=False
            )
            cur = conn.cursor()
            
            # Create database if it doesn't exist
            cur.execute("CREATE DATABASE IF NOT EXISTS hospital")
            cur.execute("USE hospital")
            
            # Create table if it doesn't exist
            cur.execute("""
                CREATE TABLE IF NOT EXISTS prescription (
                    id INT AUTO_INCREMENT PRIMARY KEY,
                    patientid VARCHAR(50),
                    nameoftablet VARCHAR(100),
                    dose VARCHAR(50),
                    numberoftablets VARCHAR(50),
                    lot VARCHAR(50),
                    issuedate VARCHAR(50),
                    expdate VARCHAR(50),
                    dailydose VARCHAR(50),
                    storage VARCHAR(100),
                    nhsnumber VARCHAR(50),
                    patientname VARCHAR(100),
                    dob VARCHAR(50),
                    patientaddress TEXT,
                    sideeffects TEXT,
                    bloodpressure VARCHAR(50),
                    medication TEXT
                )
            """)
            
            # Check if patient ID already exists
            cur.execute("SELECT COUNT(*) FROM prescription WHERE patientid = %s", (self.patientid.get(),))
            if cur.fetchone()[0] > 0:
                messagebox.showerror("Duplicate Error", "Patient ID already exists! Use Update instead.")
                conn.close()
                return
            
            # Insert data
            cur.execute("""
                INSERT INTO prescription 
                (patientid, nameoftablet, dose, numberoftablets, lot, issuedate, expdate, dailydose, storage, nhsnumber, 
                 patientname, dob, patientaddress, sideeffects, bloodpressure, medication)
                VALUES (%s,%s,%s,%s,%s,%s,%s,%s,%s,%s,%s,%s,%s,%s,%s,%s)
            """, (self.patientid.get().strip(), self.nameoftablet.get().strip(), self.dose.get().strip(), self.numberoftablets.get().strip(),
                  self.lot.get().strip(), self.issuedate.get().strip(), self.expdate.get().strip(), self.dailydose.get().strip(),
                  self.storage.get().strip(), self.nhsnumber.get().strip(), self.patientname.get().strip(), self.dob.get().strip(),
                  self.patientaddress.get().strip(), self.sideeffects.get().strip(),
                  self.bloodpressure.get().strip(), self.medication.get().strip()))
            
            if cur.rowcount > 0:
                conn.commit()
                print(f"Successfully inserted patient: {self.patientid.get()}")
                messagebox.showinfo("Success", f"Patient information saved successfully!\nPatient ID: {self.patientid.get()}")
                # Refresh the table
                self.fetch_data()
                self.clear()
            else:
                messagebox.showerror("Error", "No data was inserted")
                conn.close()
            
        except mysql.connector.Error as e:
            messagebox.showerror("Database Error", f"Database error:\n{e}\n\nPlease check if MySQL server is running.")
        except Exception as e:
            messagebox.showerror("Error", f"Error submitting data:\n{e}")

    def fetch_data(self):
        try:
            conn = mysql.connector.connect(host="localhost", user="root", password="")
            cur = conn.cursor()
            cur.execute("CREATE DATABASE IF NOT EXISTS hospital")
            cur.execute("USE hospital")
            cur.execute("""
                CREATE TABLE IF NOT EXISTS prescription (
                    id INT AUTO_INCREMENT PRIMARY KEY,
                    patientid VARCHAR(50),
                    nameoftablet VARCHAR(100),
                    dose VARCHAR(50),
                    numberoftablets VARCHAR(50),
                    lot VARCHAR(50),
                    issuedate VARCHAR(50),
                    expdate VARCHAR(50),
                    dailydose VARCHAR(50),
                    storage VARCHAR(100),
                    nhsnumber VARCHAR(50),
                    patientname VARCHAR(100),
                    dob VARCHAR(50),
                    patientaddress TEXT,
                    sideeffects TEXT,
                    bloodpressure VARCHAR(50),
                    medication TEXT
                )
            """)
            cur.execute("SELECT patientid, nameoftablet, dose, numberoftablets, lot, issuedate, expdate, dailydose, storage, nhsnumber, patientname, dob, patientaddress, sideeffects, bloodpressure, medication FROM prescription")
            rows = cur.fetchall()
            
            print(f"Fetched {len(rows)} records from database")
            
            # Clear existing data
            self.hospital_table.delete(*self.hospital_table.get_children())
            
            # Insert new data
            for row in rows:
                self.hospital_table.insert("", END, values=row)
                print(f"Inserted row: {row[0]} - {row[10]}")
                
            conn.close()
            
            # Update the table display
            self.hospital_table.update()
            
        except Exception as e:
            print(f"Error in fetch_data: {e}")
            messagebox.showerror("Error", f"Error fetching data: {e}")

    def on_table_select(self, event=""):
        """Handle table row selection"""
        cursor_row = self.hospital_table.focus()
        content = self.hospital_table.item(cursor_row)
        row = content["values"]
        if row:
            # Auto-show prescription when row is selected
            self.prescription_text.config(state=NORMAL)
            self.prescription_text.delete("1.0", END)
            prescription = f"""
🏥 MEDICAL PRESCRIPTION
{'='*50}

👤 PATIENT INFORMATION:
   Patient ID: {row[0]}
   Name: {row[10]}
   Date of Birth: {row[11]}
   Address: {row[12]}
   NHS Number: {row[9]}

💊 MEDICATION DETAILS:
   Tablet Name: {row[1]}
   Dosage: {row[2]}
   Number of Tablets: {row[3]}
   Daily Dose: {row[7]}
   Lot Number: {row[4]}

📅 DATES & STORAGE:
   Issue Date: {row[5]}
   Expiry Date: {row[6]}
   Storage Instructions: {row[8]}

⚕️ MEDICAL INFORMATION:
   Blood Pressure: {row[14]}
   Current Medication: {row[15]}
   Side Effects: {row[13]}

{'='*50}
📝 Generated by Hospital Management System
"""
            self.prescription_text.insert(END, prescription)
            self.prescription_text.config(state=DISABLED)

    def update_data(self):
        if not self.patientid.get().strip():
            messagebox.showerror("Validation Error", "Patient ID is required for update!")
            return
        try:
            conn = mysql.connector.connect(host="localhost", user="root", password="")
            cur = conn.cursor()
            cur.execute("USE hospital")
            cur.execute("""
                UPDATE prescription SET nameoftablet=%s, dose=%s, numberoftablets=%s, lot=%s, issuedate=%s,
                expdate=%s, dailydose=%s, storage=%s, nhsnumber=%s, patientname=%s, dob=%s, patientaddress=%s,
                sideeffects=%s, bloodpressure=%s, medication=%s WHERE patientid=%s
            """, (self.nameoftablet.get(), self.dose.get(), self.numberoftablets.get(), self.lot.get(),
                  self.issuedate.get(), self.expdate.get(), self.dailydose.get(), self.storage.get(),
                  self.nhsnumber.get(), self.patientname.get(), self.dob.get(),
                  self.patientaddress.get(), self.sideeffects.get(),
                  self.bloodpressure.get(), self.medication.get(), self.patientid.get()))
            if cur.rowcount == 0:
                messagebox.showwarning("Warning", "No record found to update")
            else:
                conn.commit()
                self.fetch_data()
                messagebox.showinfo("Success", "Record updated successfully")
            conn.close()
        except mysql.connector.Error as e:
            messagebox.showerror("Database Error", f"Database error:\n{e}")
        except Exception as e:
            messagebox.showerror("Error", f"Error updating data:\n{e}")

    def delete_data(self):
        if not self.patientid.get().strip():
            messagebox.showerror("Validation Error", "Patient ID is required for deletion!")
            return
        if messagebox.askyesno("Confirm Delete", "Are you sure you want to delete this record?"):
            try:
                conn = mysql.connector.connect(host="localhost", user="root", password="")
                cur = conn.cursor()
                cur.execute("USE hospital")
                cur.execute("DELETE FROM prescription WHERE patientid=%s", (self.patientid.get(),))
                if cur.rowcount == 0:
                    messagebox.showwarning("Warning", "No record found to delete")
                else:
                    conn.commit()
                    self.fetch_data()
                    self.clear()
                    messagebox.showinfo("Deleted", "Record deleted successfully")
                conn.close()
            except mysql.connector.Error as e:
                messagebox.showerror("Database Error", f"Database error:\n{e}")
            except Exception as e:
                messagebox.showerror("Error", f"Error deleting data:\n{e}")

    def clear(self):
        self.patientid.set("")
        self.nameoftablet.set("")
        self.dose.set("")
        self.numberoftablets.set("")
        self.lot.set("")
        self.issuedate.set("")
        self.expdate.set("")
        self.dailydose.set("")
        self.storage.set("")
        self.nhsnumber.set("")
        self.patientname.set("")
        self.dob.set("")
        self.patientaddress.set("")
        self.sideeffects.set("")
        self.bloodpressure.set("")
        self.medication.set("")
        self.prescription_text.config(state=NORMAL)
        self.prescription_text.delete("1.0", END)
        self.prescription_text.insert(END, "Select a patient record to view prescription details...")
        self.prescription_text.config(state=DISABLED)

    def iExit(self):
        if messagebox.askyesno("Exit", "Do you want to exit?"):
            self.root.destroy()


root = Tk()
obj = Hospital(root)
root.mainloop()
