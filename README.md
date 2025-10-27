# 🏥 PESU Diagnostic Lab Management System

🎓 **Mini Project for DBMS Subject**  
Built by **Harshith J (PES2UG23CS216)** and **Kartik Bhat Sumbly (PES2UG23CS258)**

A comprehensive Streamlit-based web application for managing a diagnostic laboratory system with full CRUD operations.

## 📋 Features

- **Dashboard**: View key statistics (total patients, appointments, revenue) and visualizations
- **Patient Management**: Add, update, delete, and search patients
- **Staff Management**: Manage staff members with roles and salary information
- **Test Management**: Manage available tests and their pricing
- **Appointment Management**: Schedule and manage patient appointments
- **Billing**: Handle billing and payments (auto-updates appointment status when paid)
- **Reports**: Manage test results and reports

## 🚀 Installation & Setup

### Prerequisites

- Python 3.7 or higher
- MySQL Server 5.7 or higher
- MySQL user with appropriate permissions

### Step 1: Database Setup

1. Create the database using the provided SQL file:

```bash
mysql -u root -p < fullcode.sql
```

Or manually run the SQL commands in your MySQL client.

### Step 2: Install Python Dependencies

```bash
pip install -r requirements.txt
```

### Step 3: Configure Database Connection

Edit the `DB_CONFIG` dictionary in `app.py` (lines 16-21) with your MySQL credentials:

```python
DB_CONFIG = {
    'host': 'localhost',
    'database': 'pesu_diagnostic_lab',
    'user': 'your_username',
    'password': 'your_password'
}
```

### Step 4: Run the Application

```bash
streamlit run app.py
```

The application will open in your default web browser at `http://localhost:8501`

## 🎯 Usage

### Dashboard

- View total patients, appointments, and revenue
- See appointments per test in a bar chart

### Patients

- **Search**: Use the search box to filter patients by name
- **Add**: Fill in the form with patient details
- **Update**: Select a patient and modify their information
- **Delete**: Select a patient and confirm deletion (double-click required)

### Staff

- Manage staff members with their roles and salaries
- Search, add, update, and delete staff records

### Tests

- Manage available medical tests
- Set prices and processing times

### Appointments

- View all appointments with patient, test, and staff details
- Create new appointments by selecting patient, test, staff, and date
- Update or cancel appointments

### Billing

- View all billing records
- Create bills for appointments
- When payment status is marked as "Paid", the appointment automatically changes to "Completed"
- Update or delete billing records

### Reports

- Manage test result reports
- Link reports to appointments
- View patient test results

## 🔐 Security Features

- Parameterized SQL queries to prevent SQL injection
- Graceful error handling with user-friendly messages
- Database transaction management with automatic commits

## 📊 Database Schema

- **Patient**: Stores patient information
- **Staff**: Stores staff member details
- **Test**: Stores available tests and pricing
- **Appointment**: Links patients with tests and staff
- **Billing**: Manages payment information
- **Report**: Stores test results

## 🛠️ Technologies Used

- **Python 3**: Backend programming
- **Streamlit**: Web framework
- **MySQL Connector**: Database connectivity
- **Pandas**: Data manipulation
- **Plotly**: Interactive charts

## 📝 Notes

- The application uses Streamlit's session state for managing UI interactions
- All database operations use parameterized queries for security
- Deletion requires double-click confirmation to prevent accidental deletion
- The billing module automatically updates appointment status when payment is marked as "Paid"

## 🤝 Support

For issues or questions, please check the application logs or database connection settings.

## 📄 License

This project is for educational purposes as part of the PESU Diagnostic Lab Management System.
