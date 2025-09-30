
"""
Hospital Management System - Database Setup and Launcher
Run this file first to set up the database and launch the application
"""

import mysql.connector
from mysql.connector import Error
import subprocess
import sys
import os

def setup_database():
    """Create database and tables if they don't exist"""
    try:
        print("Setting up Hospital Management System database...")
        
        # Connect to MySQL server
        connection = mysql.connector.connect(
            host='localhost',
            user='root',
            password=''
        )
        cursor = connection.cursor()
        
        # Create database
        cursor.execute("CREATE DATABASE IF NOT EXISTS hospital")
        cursor.execute("USE hospital")
        print("[OK] Database 'hospital' created/verified")
        
        # Create prescription table
        prescription_table = """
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
        """
        cursor.execute(prescription_table)
        print("[OK] Prescription table created/verified")
        
        # Create staff table
        staff_table = """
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
            created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP
        )
        """
        cursor.execute(staff_table)
        print("[OK] Staff table created/verified")
        
        # Create admin table
        admin_table = """
        CREATE TABLE IF NOT EXISTS admin (
            id INT AUTO_INCREMENT PRIMARY KEY,
            username VARCHAR(50) UNIQUE NOT NULL,
            password VARCHAR(100) NOT NULL,
            created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP
        )
        """
        cursor.execute(admin_table)
        print("[OK] Admin table created/verified")
        
        # Insert default admin if not exists
        cursor.execute("SELECT COUNT(*) FROM admin WHERE username = 'admin'")
        if cursor.fetchone()[0] == 0:
            cursor.execute("INSERT INTO admin (username, password) VALUES ('admin', 'admin123')")
            print("[OK] Default admin account created (username: admin, password: admin123)")
        
        connection.commit()
        print("[OK] Database setup completed successfully!")
        return True
        
    except Error as e:
        print(f"[ERROR] Error setting up database: {e}")
        return False
    finally:
        if connection.is_connected():
            cursor.close()
            connection.close()

def create_background_image():
    """Create background image if PIL is available"""
    try:
        from PIL import Image, ImageDraw
        
        # Create image
        width, height = 900, 700
        img = Image.new('RGB', (width, height), color='#2c3e50')
        draw = ImageDraw.Draw(img)
        
        # Create gradient effect
        for y in range(height):
            r = int(44 + (52 - 44) * y / height)
            g = int(62 + (73 - 62) * y / height) 
            b = int(80 + (94 - 80) * y / height)
            draw.line([(0, y), (width, y)], fill=(r, g, b))
        
        # Add geometric shapes
        draw.ellipse([width-200, -50, width+50, 200], fill='#34495e', outline='#3498db', width=3)
        draw.ellipse([50, height-150, 150, height-50], fill='#34495e', outline='#27ae60', width=2)
        
        # Medical cross
        cross_x, cross_y = 100, 100
        cross_size = 40
        draw.rectangle([cross_x-5, cross_y-cross_size, cross_x+5, cross_y+cross_size], fill='#ecf0f1')
        draw.rectangle([cross_x-cross_size, cross_y-5, cross_x+cross_size, cross_y+5], fill='#ecf0f1')
        
        img.save('hosp.jpg', 'JPEG', quality=95)
        print("[OK] Background image created")
        
    except ImportError:
        print("! PIL not available, background image not created")
    except Exception as e:
        print(f"! Could not create background image: {e}")

def launch_application():
    """Launch the hospital management system"""
    try:
        print("\nLaunching Hospital Management System...")
        if os.path.exists("register.py"):
            subprocess.Popen([sys.executable, "register.py"])
            print("[OK] Application launched successfully!")
        else:
            print("[ERROR] register.py not found!")
    except Exception as e:
        print(f"[ERROR] Error launching application: {e}")

def main():
    """Main setup and launch function"""
    print("=" * 60)
    print("    HOSPITAL MANAGEMENT SYSTEM - SETUP & LAUNCHER")
    print("=" * 60)
    
    # Setup database
    if setup_database():
        # Create background image
        create_background_image()
        
        # Launch application
        launch_application()
        
        print("\n" + "=" * 60)
        print("Setup completed! The application should now be running.")
        print("Default admin credentials: username='admin', password='admin123'")
        print("=" * 60)
    else:
        print("\n[ERROR] Setup failed! Please check your MySQL installation.")
        input("Press Enter to exit...")

if __name__ == "__main__":
    main()