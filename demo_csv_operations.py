"""
CSV File Operations Demonstration
This script demonstrates the key CSV operations used in the MediHelp+ project
Perfect for showing the professor how Python file handling works
"""

import csv

# =============================================================================
# DEMONSTRATION 1: Reading from CSV file
# =============================================================================
print("=" * 60)
print("DEMONSTRATION 1: Reading Doctor Data from CSV")
print("=" * 60)

# Open the CSV file and read all doctors
with open('data/doctors.csv', 'r', newline='', encoding='utf-8') as file:
    reader = csv.DictReader(file)  # DictReader converts each row to a dictionary
    
    print("\nAll doctors in the system:")
    print("-" * 60)
    
    for row in reader:
        print(f"Doctor ID: {row['doctor_id']}")
        print(f"Name: {row['name']}")
        print(f"Specialty: {row['specialty']}")
        print(f"Email: {row['email']}")
        print("-" * 60)

# =============================================================================
# DEMONSTRATION 2: Filtering data (Search by specialty)
# =============================================================================
print("\n" + "=" * 60)
print("DEMONSTRATION 2: Filtering Doctors by Specialty")
print("=" * 60)

search_specialty = "Primary Care"
print(f"\nSearching for doctors with specialty: {search_specialty}\n")

with open('data/doctors.csv', 'r', newline='', encoding='utf-8') as file:
    reader = csv.DictReader(file)
    
    found_doctors = []
    for row in reader:
        if row['specialty'] == search_specialty:
            found_doctors.append(row)
    
    print(f"Found {len(found_doctors)} doctor(s):")
    for doctor in found_doctors:
        print(f"  - {doctor['name']} ({doctor['email']})")

# =============================================================================
# DEMONSTRATION 3: Appending new data to CSV
# =============================================================================
print("\n" + "=" * 60)
print("DEMONSTRATION 3: Adding New Appointment (Append to CSV)")
print("=" * 60)

# First, let's count current appointments
with open('data/appointments.csv', 'r', newline='', encoding='utf-8') as file:
    reader = csv.DictReader(file)
    appointments = list(reader)
    current_count = len(appointments)

print(f"\nCurrent number of appointments: {current_count}")

# Create a new appointment
new_appointment = {
    'appointment_id': str(current_count + 1),
    'patient_id': '999',
    'patient_name': 'Demo Patient',
    'doctor_id': '1',
    'doctor_name': 'Dr. Sarah Johnson',
    'specialty': 'Primary Care',
    'date': '2025-11-01',
    'time': '10:00 AM',
    'status': 'Demo'
}

print("\nNew appointment to be added:")
for key, value in new_appointment.items():
    print(f"  {key}: {value}")

# Note: In actual demo, you would uncomment this to append
# print("\nAppending to CSV file...")
# fieldnames = ['appointment_id', 'patient_id', 'patient_name', 'doctor_id', 
#               'doctor_name', 'specialty', 'date', 'time', 'status']
# with open('data/appointments.csv', 'a', newline='', encoding='utf-8') as file:
#     writer = csv.DictWriter(file, fieldnames=fieldnames)
#     writer.writerow(new_appointment)
# print("Appointment added successfully!")

print("\n(Append operation commented out to preserve demo data)")

# =============================================================================
# DEMONSTRATION 4: Login Authentication (Reading and Matching)
# =============================================================================
print("\n" + "=" * 60)
print("DEMONSTRATION 4: Patient Login Authentication")
print("=" * 60)

# Simulate a login attempt
login_email = "john.smith@email.com"
login_password = "password123"

print(f"\nAttempting login with:")
print(f"  Email: {login_email}")
print(f"  Password: {login_password}")

# Read patients CSV and check credentials
with open('data/patients.csv', 'r', newline='', encoding='utf-8') as file:
    reader = csv.DictReader(file)
    
    login_successful = False
    for row in reader:
        if row['email'] == login_email:
            # In real app, we hash the password for security
            # Here we show the basic comparison
            if row['password'] == login_password:
                login_successful = True
                print(f"\n✓ Login successful!")
                print(f"  Welcome, {row['name']}")
                print(f"  Patient ID: {row['patient_id']}")
            break
    
    if not login_successful:
        print("\n✗ Login failed - Invalid credentials")

# =============================================================================
# DEMONSTRATION 5: Counting Statistics
# =============================================================================
print("\n" + "=" * 60)
print("DEMONSTRATION 5: Calculating System Statistics")
print("=" * 60)

# Count doctors
with open('data/doctors.csv', 'r', newline='', encoding='utf-8') as file:
    doctor_count = len(list(csv.DictReader(file)))

# Count patients
with open('data/patients.csv', 'r', newline='', encoding='utf-8') as file:
    patient_count = len(list(csv.DictReader(file)))

# Count appointments
with open('data/appointments.csv', 'r', newline='', encoding='utf-8') as file:
    appointment_count = len(list(csv.DictReader(file)))

print(f"\nSystem Statistics:")
print(f"  Total Doctors: {doctor_count}")
print(f"  Total Patients: {patient_count}")
print(f"  Total Appointments: {appointment_count}")

print("\n" + "=" * 60)
print("CSV Demonstration Complete!")
print("=" * 60)
print("\nKey Concepts Demonstrated:")
print("  1. Reading CSV files using csv.DictReader()")
print("  2. Filtering and searching data")
print("  3. Appending new records")
print("  4. Data validation and authentication")
print("  5. Statistical calculations")
print("\nThese same techniques are used throughout the Flask application!")
