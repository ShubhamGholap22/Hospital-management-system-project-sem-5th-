# Hospital Management System

A comprehensive hospital management system built with Python and Tkinter for managing patient records, prescriptions, and staff information.

## Features

- **Patient Management**: Add, update, delete, and view patient records
- **Prescription Management**: Create and manage medical prescriptions
- **Staff Registration**: Register hospital staff with detailed information
- **Admin Panel**: Administrative access to view all staff members
- **Modern UI**: Clean and professional user interface
- **Database Integration**: MySQL database for data persistence

## Prerequisites

Before running the application, ensure you have:

1. **Python 3.6+** installed
2. **MySQL Server** running on localhost
3. Required Python packages:
   ```bash
   pip install mysql-connector-python pillow
   ```

## Quick Start

1. **Run the setup script** (recommended):
   ```bash
   python run_setup.py
   ```
   This will:
   - Create the database and tables automatically
   - Set up default admin account
   - Launch the application

2. **Or run manually**:
   ```bash
   python register.py
   ```

## Default Credentials

- **Admin Login**: 
  - Username: `admin`
  - Password: `admin123`

## File Structure

- `register.py` - Main application with staff registration and login
- `hospital.py` - Patient and prescription management system
- `demo.py` - Alternative prescription management interface
- `run_setup.py` - Database setup and launcher script
- `setup_database.py` - Database initialization script
- `create_background.py` - Background image generator

## Usage

### Staff Registration
1. Open the application
2. Go to "Staff Registration" tab
3. Fill in all required fields
4. Click "Register Staff"

### Staff Login
1. Go to "Staff Login" tab
2. Enter your username and password
3. Click "Login" to access the patient management system

### Admin Panel
1. Go to "Admin Panel" tab
2. Enter admin credentials
3. View all registered staff members

### Patient Management
1. After staff login, the patient management system opens
2. Fill in patient information
3. Click "Submit Patient Information" to save
4. Use control buttons to Update, Delete, or Clear records
5. View prescription details by selecting a patient record

## Database Schema

### Tables Created:
- `prescription` - Patient and prescription data
- `staff` - Hospital staff information
- `admin` - Administrator accounts

## Troubleshooting

### Common Issues:

1. **Database Connection Error**:
   - Ensure MySQL server is running
   - Check if localhost connection is allowed
   - Verify MySQL credentials

2. **Module Import Error**:
   ```bash
   pip install mysql-connector-python pillow
   ```

3. **Background Image Not Loading**:
   - Run `python create_background.py` to generate the image
   - Or ensure `hosp.jpg` exists in the project directory

4. **Permission Errors**:
   - Run as administrator if needed
   - Check file permissions

## Features Overview

### Patient Information Fields:
- Patient ID, Name, Date of Birth
- Address, NHS Number
- Blood Pressure, Medication history

### Prescription Fields:
- Tablet Name, Dose, Number of Tablets
- Lot Number, Issue/Expiry Dates
- Daily Dose, Storage Instructions
- Side Effects

### Staff Registration Fields:
- Full Name, Gender, Designation
- Department, Qualifications
- Phone, Email, Medical License
- Username, Password

## Security Notes

- Change default admin password after first login
- Use strong passwords for staff accounts
- Regularly backup the database
- Consider implementing password hashing for production use

## Support

For issues or questions:
1. Check the troubleshooting section
2. Verify all prerequisites are met
3. Ensure database is properly set up

## License

This project is for educational and internal hospital use.