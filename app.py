# lab_management_app.py
import streamlit as st
import mysql.connector
from mysql.connector import Error
import pandas as pd

# --------------------------
# Database Connection
# --------------------------
def get_connection():
    return mysql.connector.connect(
        host='localhost',
        user='root',
        password='Password1@3$',  # Replace with your MySQL root password
        database='pesu_diagnostic_lab'
    )

# --------------------------
# Helper Functions
# --------------------------
def run_query(query, params=None, fetch=False):
    conn = get_connection()
    cursor = conn.cursor(dictionary=True)
    try:
        cursor.execute(query, params or ())
        if fetch:
            result = cursor.fetchall()
        else:
            conn.commit()
            result = None
        return result
    except Error as e:
        st.error(f"Error: {e}")
    finally:
        cursor.close()
        conn.close()

# --------------------------
# Streamlit App
# --------------------------
st.title("PESU Diagnostic Lab Management System")

menu = ["Dashboard", "Patients", "Staff", "Tests", "Appointments", "Billing", "Reports"]
choice = st.sidebar.selectbox("Menu", menu)

# --------------------------
# Dashboard
# --------------------------
if choice == "Dashboard":
    st.subheader("Dashboard")
    
    # Total Patients
    total_patients = run_query("SELECT COUNT(*) AS total FROM Patient", fetch=True)[0]['total']
    total_staff = run_query("SELECT COUNT(*) AS total FROM Staff", fetch=True)[0]['total']
    total_tests = run_query("SELECT COUNT(*) AS total FROM Test", fetch=True)[0]['total']
    total_appointments = run_query("SELECT COUNT(*) AS total FROM Appointment", fetch=True)[0]['total']
    
    col1, col2, col3, col4 = st.columns(4)
    col1.metric("Patients", total_patients)
    col2.metric("Staff", total_staff)
    col3.metric("Tests", total_tests)
    col4.metric("Appointments", total_appointments)
    
    # Revenue
    total_revenue = run_query("SELECT SUM(total_amount) AS revenue FROM Billing WHERE payment_status='Paid'", fetch=True)[0]['revenue'] or 0
    st.metric("Total Revenue (Paid)", f"₹{total_revenue}")

# --------------------------
# Patients CRUD
# --------------------------
elif choice == "Patients":
    st.subheader("Manage Patients")
    sub_menu = ["View Patients", "Add Patient", "Update Patient", "Delete Patient"]
    action = st.selectbox("Action", sub_menu)
    
    if action == "View Patients":
        patients = run_query("SELECT * FROM Patient", fetch=True)
        st.dataframe(pd.DataFrame(patients))
        
    elif action == "Add Patient":
        with st.form("Add Patient"):
            name = st.text_input("Name")
            age = st.number_input("Age", min_value=0)
            gender = st.selectbox("Gender", ["Male", "Female", "Other"])
            phone = st.text_input("Phone")
            address = st.text_input("Address")
            email = st.text_input("Email")
            submitted = st.form_submit_button("Add Patient")
            if submitted:
                run_query(
                    "INSERT INTO Patient (name, age, gender, phone, address, email) VALUES (%s,%s,%s,%s,%s,%s)",
                    (name, age, gender, phone, address, email)
                )
                st.success("Patient added successfully!")

    elif action == "Update Patient":
        patients = run_query("SELECT patient_id, name FROM Patient", fetch=True)
        patient_dict = {p['name']: p['patient_id'] for p in patients}
        selected = st.selectbox("Select Patient", list(patient_dict.keys()))
        patient_id = patient_dict[selected]
        data = run_query("SELECT * FROM Patient WHERE patient_id=%s", (patient_id,), fetch=True)[0]
        
        with st.form("Update Patient"):
            name = st.text_input("Name", data['name'])
            age = st.number_input("Age", min_value=0, value=data['age'])
            gender = st.selectbox("Gender", ["Male", "Female", "Other"], index=["Male","Female","Other"].index(data['gender']))
            phone = st.text_input("Phone", data['phone'])
            address = st.text_input("Address", data['address'])
            email = st.text_input("Email", data['email'])
            submitted = st.form_submit_button("Update Patient")
            if submitted:
                run_query(
                    "UPDATE Patient SET name=%s, age=%s, gender=%s, phone=%s, address=%s, email=%s WHERE patient_id=%s",
                    (name, age, gender, phone, address, email, patient_id)
                )
                st.success("Patient updated successfully!")

    elif action == "Delete Patient":
        patients = run_query("SELECT patient_id, name FROM Patient", fetch=True)
        patient_dict = {p['name']: p['patient_id'] for p in patients}
        selected = st.selectbox("Select Patient", list(patient_dict.keys()))
        patient_id = patient_dict[selected]
        if st.button("Delete Patient"):
            run_query("DELETE FROM Patient WHERE patient_id=%s", (patient_id,))
            st.success("Patient deleted successfully!")

# --------------------------
# Staff CRUD
# --------------------------
elif choice == "Staff":
    st.subheader("Manage Staff")
    sub_menu = ["View Staff", "Add Staff", "Update Staff", "Delete Staff"]
    action = st.selectbox("Action", sub_menu)
    
    if action == "View Staff":
        staff = run_query("SELECT * FROM Staff", fetch=True)
        st.dataframe(pd.DataFrame(staff))
        
    elif action == "Add Staff":
        with st.form("Add Staff"):
            name = st.text_input("Name")
            role = st.text_input("Role")
            phone = st.text_input("Phone")
            salary = st.number_input("Salary", min_value=0.0, format="%.2f")
            submitted = st.form_submit_button("Add Staff")
            if submitted:
                run_query(
                    "INSERT INTO Staff (name, role, phone, salary) VALUES (%s,%s,%s,%s)",
                    (name, role, phone, salary)
                )
                st.success("Staff added successfully!")

    elif action == "Update Staff":
        staff_list = run_query("SELECT staff_id, name FROM Staff", fetch=True)
        staff_dict = {s['name']: s['staff_id'] for s in staff_list}
        selected = st.selectbox("Select Staff", list(staff_dict.keys()))
        staff_id = staff_dict[selected]
        data = run_query("SELECT * FROM Staff WHERE staff_id=%s", (staff_id,), fetch=True)[0]
        
        with st.form("Update Staff"):
            name = st.text_input("Name", data['name'])
            role = st.text_input("Role", data['role'])
            phone = st.text_input("Phone", data['phone'])
            salary = st.number_input("Salary", min_value=0.0, value=float(data['salary']), format="%.2f")
            submitted = st.form_submit_button("Update Staff")
            if submitted:
                run_query(
                    "UPDATE Staff SET name=%s, role=%s, phone=%s, salary=%s WHERE staff_id=%s",
                    (name, role, phone, salary, staff_id)
                )
                st.success("Staff updated successfully!")

    elif action == "Delete Staff":
        staff_list = run_query("SELECT staff_id, name FROM Staff", fetch=True)
        staff_dict = {s['name']: s['staff_id'] for s in staff_list}
        selected = st.selectbox("Select Staff", list(staff_dict.keys()))
        staff_id = staff_dict[selected]
        if st.button("Delete Staff"):
            run_query("DELETE FROM Staff WHERE staff_id=%s", (staff_id,))
            st.success("Staff deleted successfully!")

# --------------------------
# Tests CRUD
# --------------------------
elif choice == "Tests":
    st.subheader("Manage Tests")
    sub_menu = ["View Tests", "Add Test", "Update Test", "Delete Test"]
    action = st.selectbox("Action", sub_menu)
    
    if action == "View Tests":
        tests = run_query("SELECT * FROM Test", fetch=True)
        st.dataframe(pd.DataFrame(tests))
        
    elif action == "Add Test":
        with st.form("Add Test"):
            name = st.text_input("Test Name")
            price = st.number_input("Price", min_value=0.0, format="%.2f")
            time = st.text_input("Processing Time")
            submitted = st.form_submit_button("Add Test")
            if submitted:
                run_query(
                    "INSERT INTO Test (test_name, price, processing_time) VALUES (%s,%s,%s)",
                    (name, price, time)
                )
                st.success("Test added successfully!")

    elif action == "Update Test":
        tests = run_query("SELECT test_id, test_name FROM Test", fetch=True)
        test_dict = {t['test_name']: t['test_id'] for t in tests}
        selected = st.selectbox("Select Test", list(test_dict.keys()))
        test_id = test_dict[selected]
        data = run_query("SELECT * FROM Test WHERE test_id=%s", (test_id,), fetch=True)[0]
        
        with st.form("Update Test"):
            name = st.text_input("Test Name", data['test_name'])
            price = st.number_input("Price", min_value=0.0, value=float(data['price']), format="%.2f")
            time = st.text_input("Processing Time", data['processing_time'])
            submitted = st.form_submit_button("Update Test")
            if submitted:
                run_query(
                    "UPDATE Test SET test_name=%s, price=%s, processing_time=%s WHERE test_id=%s",
                    (name, price, time, test_id)
                )
                st.success("Test updated successfully!")

    elif action == "Delete Test":
        tests = run_query("SELECT test_id, test_name FROM Test", fetch=True)
        test_dict = {t['test_name']: t['test_id'] for t in tests}
        selected = st.selectbox("Select Test", list(test_dict.keys()))
        test_id = test_dict[selected]
        if st.button("Delete Test"):
            run_query("DELETE FROM Test WHERE test_id=%s", (test_id,))
            st.success("Test deleted successfully!")

# --------------------------
# Appointments CRUD
# --------------------------
elif choice == "Appointments":
    st.subheader("Manage Appointments")
    sub_menu = ["View Appointments", "Add Appointment", "Update Status", "Delete Appointment"]
    action = st.selectbox("Action", sub_menu)
    
    if action == "View Appointments":
        query = """
        SELECT A.appointment_id, P.name AS Patient, T.test_name AS Test, S.name AS Staff, 
               A.appointment_date, A.status
        FROM Appointment A
        JOIN Patient P ON A.patient_id = P.patient_id
        JOIN Test T ON A.test_id = T.test_id
        JOIN Staff S ON A.staff_id = S.staff_id
        """
        appointments = run_query(query, fetch=True)
        st.dataframe(pd.DataFrame(appointments))
    
    elif action == "Add Appointment":
        patients = run_query("SELECT patient_id, name FROM Patient", fetch=True)
        tests = run_query("SELECT test_id, test_name FROM Test", fetch=True)
        staff = run_query("SELECT staff_id, name FROM Staff", fetch=True)
        
        patient_dict = {p['name']: p['patient_id'] for p in patients}
        test_dict = {t['test_name']: t['test_id'] for t in tests}
        staff_dict = {s['name']: s['staff_id'] for s in staff}
        
        with st.form("Add Appointment"):
            patient = st.selectbox("Patient", list(patient_dict.keys()))
            test = st.selectbox("Test", list(test_dict.keys()))
            staff_member = st.selectbox("Staff", list(staff_dict.keys()))
            date = st.date_input("Appointment Date")
            submitted = st.form_submit_button("Add Appointment")
            if submitted:
                run_query(
                    "INSERT INTO Appointment (patient_id, test_id, staff_id, appointment_date) VALUES (%s,%s,%s,%s)",
                    (patient_dict[patient], test_dict[test], staff_dict[staff_member], date)
                )
                st.success("Appointment scheduled successfully!")

    elif action == "Update Status":
        appointments = run_query("SELECT appointment_id, appointment_date, status FROM Appointment", fetch=True)
        appt_dict = {f"{a['appointment_id']} - {a['appointment_date']} ({a['status']})": a['appointment_id'] for a in appointments}
        selected = st.selectbox("Select Appointment", list(appt_dict.keys()))
        appt_id = appt_dict[selected]
        status = st.selectbox("Status", ["Scheduled", "Completed", "Cancelled"])
        if st.button("Update Status"):
            run_query("UPDATE Appointment SET status=%s WHERE appointment_id=%s", (status, appt_id))
            st.success("Appointment status updated!")

    elif action == "Delete Appointment":
        appointments = run_query("SELECT appointment_id, appointment_date FROM Appointment", fetch=True)
        appt_dict = {f"{a['appointment_id']} - {a['appointment_date']}": a['appointment_id'] for a in appointments}
        selected = st.selectbox("Select Appointment", list(appt_dict.keys()))
        appt_id = appt_dict[selected]
        if st.button("Delete Appointment"):
            run_query("DELETE FROM Appointment WHERE appointment_id=%s", (appt_id,))
            st.success("Appointment deleted!")

# --------------------------
# Billing CRUD
# --------------------------
elif choice == "Billing":
    st.subheader("Manage Billing")
    sub_menu = ["View Bills", "Add Bill", "Update Payment Status"]
    action = st.selectbox("Action", sub_menu)
    
    if action == "View Bills":
        query = """
        SELECT B.bill_id, P.name AS Patient, T.test_name AS Test, B.total_amount, B.payment_status
        FROM Billing B
        JOIN Appointment A ON B.appointment_id = A.appointment_id
        JOIN Patient P ON A.patient_id = P.patient_id
        JOIN Test T ON A.test_id = T.test_id
        """
        bills = run_query(query, fetch=True)
        st.dataframe(pd.DataFrame(bills))
    
    elif action == "Add Bill":
        appointments = run_query("SELECT appointment_id FROM Appointment", fetch=True)
        appt_dict = {f"{a['appointment_id']}": a['appointment_id'] for a in appointments}
        with st.form("Add Bill"):
            appt = st.selectbox("Appointment ID", list(appt_dict.keys()))
            amount = st.number_input("Total Amount", min_value=0.0, format="%.2f")
            status = st.selectbox("Payment Status", ["Pending", "Paid"])
            submitted = st.form_submit_button("Add Bill")
            if submitted:
                run_query(
                    "INSERT INTO Billing (appointment_id, total_amount, payment_status) VALUES (%s,%s,%s)",
                    (appt_dict[appt], amount, status)
                )
                st.success("Bill added successfully!")

    elif action == "Update Payment Status":
        bills = run_query("SELECT bill_id, payment_status FROM Billing", fetch=True)
        bill_dict = {f"{b['bill_id']} ({b['payment_status']})": b['bill_id'] for b in bills}
        selected = st.selectbox("Select Bill", list(bill_dict.keys()))
        bill_id = bill_dict[selected]
        status = st.selectbox("Payment Status", ["Pending", "Paid"])
        if st.button("Update Status"):
            run_query("UPDATE Billing SET payment_status=%s WHERE bill_id=%s", (status, bill_id))
            st.success("Payment status updated!")

# --------------------------
# Reports
# --------------------------
elif choice == "Reports":
    st.subheader("Manage Reports")
    sub_menu = ["View Reports", "Add Report"]
    action = st.selectbox("Action", sub_menu)
    
    if action == "View Reports":
        query = """
        SELECT R.report_id, P.name AS Patient, T.test_name AS Test, R.result_summary, R.report_date
        FROM Report R
        JOIN Appointment A ON R.appointment_id = A.appointment_id
        JOIN Patient P ON A.patient_id = P.patient_id
        JOIN Test T ON A.test_id = T.test_id
        """
        reports = run_query(query, fetch=True)
        st.dataframe(pd.DataFrame(reports))
    
    elif action == "Add Report":
        appointments = run_query("SELECT appointment_id FROM Appointment", fetch=True)
        appt_dict = {f"{a['appointment_id']}": a['appointment_id'] for a in appointments}
        with st.form("Add Report"):
            appt = st.selectbox("Appointment ID", list(appt_dict.keys()))
            summary = st.text_area("Result Summary")
            date = st.date_input("Report Date")
            submitted = st.form_submit_button("Add Report")
            if submitted:
                run_query(
                    "INSERT INTO Report (appointment_id, result_summary, report_date) VALUES (%s,%s,%s)",
                    (appt_dict[appt], summary, date)
                )
                st.success("Report added successfully!")
                #ASSIGNMENT COMPLETE
