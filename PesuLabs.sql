-- ===========================================
-- PESU DIAGNOSTIC LAB MANAGEMENT SYSTEM
-- ===========================================

-- Drop existing database if needed and recreate
DROP DATABASE IF EXISTS pesu_diagnostic_lab;
CREATE DATABASE pesu_diagnostic_lab;
USE pesu_diagnostic_lab;

-- ===========================================
-- DDL: Table Creation
-- ===========================================
CREATE TABLE Patient (
    patient_id INT AUTO_INCREMENT PRIMARY KEY,
    name VARCHAR(100),
    age INT,
    gender VARCHAR(10),
    phone VARCHAR(15),
    address VARCHAR(255),
    email VARCHAR(100)
);

CREATE TABLE Staff (
    staff_id INT AUTO_INCREMENT PRIMARY KEY,
    name VARCHAR(100),
    role VARCHAR(50),
    phone VARCHAR(15),
    salary DECIMAL(10, 2)
);

CREATE TABLE Test (
    test_id INT AUTO_INCREMENT PRIMARY KEY,
    test_name VARCHAR(100),
    price DECIMAL(10, 2),
    processing_time VARCHAR(50)
);

CREATE TABLE Appointment (
    appointment_id INT AUTO_INCREMENT PRIMARY KEY,
    patient_id INT,
    test_id INT,
    staff_id INT,
    appointment_date DATE,
    status VARCHAR(20) DEFAULT 'Scheduled',
    FOREIGN KEY (patient_id) REFERENCES Patient(patient_id),
    FOREIGN KEY (test_id) REFERENCES Test(test_id),
    FOREIGN KEY (staff_id) REFERENCES Staff(staff_id)
);

CREATE TABLE Billing (
    bill_id INT AUTO_INCREMENT PRIMARY KEY,
    appointment_id INT,
    total_amount DECIMAL(10, 2),
    payment_status VARCHAR(20) DEFAULT 'Pending',
    FOREIGN KEY (appointment_id) REFERENCES Appointment(appointment_id)
);

CREATE TABLE Report (
    report_id INT AUTO_INCREMENT PRIMARY KEY,
    appointment_id INT,
    result_summary TEXT,
    report_date DATE,
    FOREIGN KEY (appointment_id) REFERENCES Appointment(appointment_id)
);

-- ===========================================
-- DML: Insert Sample Data
-- ===========================================
INSERT INTO Patient (name, age, gender, phone, address, email) VALUES 
('Riya Sharma', 25, 'Female', '9876543210', 'Bangalore', 'riya@gmail.com'),
('Arjun Mehta', 32, 'Male', '9988776655', 'Mysore', 'arjun@gmail.com'),
('Sneha Patel', 29, 'Female', '9887766554', 'Hubli', 'sneha@gmail.com');

INSERT INTO Staff (name, role, phone, salary) VALUES 
('Dr. Sneha Rao', 'Pathologist', '9785632140', 60000),
('Rahul Nair', 'Technician', '9765412365', 40000),
('Anita Reddy', 'Receptionist', '9765412389', 30000);

INSERT INTO Test (test_name, price, processing_time) VALUES 
('Blood Test', 500, '1 day'),
('X-Ray', 800, '2 hours'),
('MRI Scan', 3000, '1 day');

INSERT INTO Appointment (patient_id, test_id, staff_id, appointment_date, status) VALUES 
(1, 1, 2, '2025-10-28', 'Scheduled'),
(2, 2, 1, '2025-10-29', 'Scheduled'),
(3, 3, 1, '2025-10-30', 'Scheduled');

INSERT INTO Billing (appointment_id, total_amount, payment_status) VALUES 
(1, 500, 'Paid'),
(2, 800, 'Pending'),
(3, 3000, 'Pending');

INSERT INTO Report (appointment_id, result_summary, report_date) VALUES 
(1, 'Blood sugar levels normal', '2025-10-29');

-- ===========================================
-- QUERIES: Run these to verify data
-- ===========================================

-- Nested Query: Patients with scheduled appointments
SELECT name FROM Patient
WHERE patient_id IN (
    SELECT patient_id FROM Appointment WHERE status = 'Scheduled'
);

-- Join Query: View all appointment details
SELECT P.name AS Patient, T.test_name AS Test, S.name AS Staff, 
       A.appointment_date, A.status
FROM Appointment A
JOIN Patient P ON A.patient_id = P.patient_id
JOIN Test T ON A.test_id = T.test_id
JOIN Staff S ON A.staff_id = S.staff_id;

-- Aggregate: Total Revenue
SELECT SUM(total_amount) AS Total_Revenue FROM Billing WHERE payment_status = 'Paid';

-- Aggregate: Appointments per Test
SELECT T.test_name, COUNT(A.appointment_id) AS Total_Appointments
FROM Appointment A
JOIN Test T ON A.test_id = T.test_id
GROUP BY T.test_name;

-- Aggregate: Average Test Cost
SELECT AVG(price) AS Average_Test_Cost FROM Test;

-- Aggregate: Staff Workload
SELECT S.name AS Staff, COUNT(A.appointment_id) AS Total_Assigned
FROM Appointment A
JOIN Staff S ON A.staff_id = S.staff_id
GROUP BY S.name;
