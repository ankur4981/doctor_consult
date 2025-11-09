"""
MediHelp+ Database Migration Script
Migrates data from CSV files to SQLite3 database
"""

import csv
import os
from database import DatabaseManager, hash_password

def migrate_csv_to_sqlite():
    """Migrate all data from CSV files to SQLite database"""
    
    # Initialize database
    db = DatabaseManager()
    
    # CSV file paths
    doctors_file = 'data/doctors.csv'
    patients_file = 'data/patients.csv'
    appointments_file = 'data/appointments.csv'
    
    print("Starting database migration from CSV files...")
    
    # Migrate doctors
    if os.path.exists(doctors_file):
        print("Migrating doctors...")
        with open(doctors_file, 'r', encoding='utf-8') as file:
            reader = csv.DictReader(file)
            doctors_count = 0
            for row in reader:
                doctor_data = {
                    'name': row['name'],
                    'specialty': row['specialty'],
                    'email': row['email'],
                    'phone': row['phone'],
                    'availability': row['availability']
                }
                db.insert_doctor(doctor_data)
                doctors_count += 1
        print(f"✓ Migrated {doctors_count} doctors")
    else:
        print("⚠ Doctors CSV file not found, skipping...")
    
    # Migrate patients
    if os.path.exists(patients_file):
        print("Migrating patients...")
        with open(patients_file, 'r', encoding='utf-8') as file:
            reader = csv.DictReader(file)
            patients_count = 0
            for row in reader:
                # Hash password if it's not already hashed
                password = row['password']
                if len(password) != 64:  # Not hashed yet
                    password = hash_password(password)
                
                patient_data = {
                    'name': row['name'],
                    'email': row['email'],
                    'phone': row['phone'],
                    'password': password
                }
                db.insert_patient(patient_data)
                patients_count += 1
        print(f"✓ Migrated {patients_count} patients")
    else:
        print("⚠ Patients CSV file not found, skipping...")
    
    # Migrate appointments
    if os.path.exists(appointments_file):
        print("Migrating appointments...")
        with open(appointments_file, 'r', encoding='utf-8') as file:
            reader = csv.DictReader(file)
            appointments_count = 0
            for row in reader:
                appointment_data = {
                    'patient_id': int(row['patient_id']),
                    'patient_name': row['patient_name'],
                    'doctor_id': int(row['doctor_id']),
                    'doctor_name': row['doctor_name'],
                    'specialty': row['specialty'],
                    'date': row['date'],
                    'time': row['time'],
                    'status': row.get('status', 'Confirmed')
                }
                db.insert_appointment(appointment_data)
                appointments_count += 1
        print(f"✓ Migrated {appointments_count} appointments")
    else:
        print("⚠ Appointments CSV file not found, skipping...")
    
    # Show final statistics
    stats = db.get_statistics()
    print("\n📊 Migration completed successfully!")
    print(f"Total doctors: {stats['total_doctors']}")
    print(f"Total patients: {stats['total_patients']}")
    print(f"Total appointments: {stats['total_appointments']}")

def create_sample_data():
    """Create sample data if CSV files don't exist"""
    
    db = DatabaseManager()
    
    print("Creating sample data...")
    
    # Sample doctors
    sample_doctors = [
        {
            'name': 'Dr. Sarah Johnson',
            'specialty': 'Primary Care',
            'email': 'sarah.johnson@medicare.com',
            'phone': '555-0101',
            'availability': 'Monday-Friday 9AM-5PM'
        },
        {
            'name': 'Dr. Michael Chen',
            'specialty': 'Mental & Behavioral Health',
            'email': 'michael.chen@medicare.com',
            'phone': '555-0102',
            'availability': 'Monday-Saturday 10AM-6PM'
        },
        {
            'name': 'Dr. Emily Rodriguez',
            'specialty': "Women's Health",
            'email': 'emily.rodriguez@medicare.com',
            'phone': '555-0103',
            'availability': 'Tuesday-Saturday 8AM-4PM'
        },
        {
            'name': 'Dr. James Williams',
            'specialty': "Children's Health",
            'email': 'james.williams@medicare.com',
            'phone': '555-0104',
            'availability': 'Monday-Friday 9AM-5PM'
        }
    ]
    
    # Sample patients
    sample_patients = [
        {
            'name': 'John Smith',
            'email': 'john.smith@email.com',
            'phone': '555-1001',
            'password': hash_password('password123')
        },
        {
            'name': 'Emma Davis',
            'email': 'emma.davis@email.com',
            'phone': '555-1002',
            'password': hash_password('password123')
        }
    ]
    
    # Insert sample data
    for doctor in sample_doctors:
        db.insert_doctor(doctor)
    
    for patient in sample_patients:
        db.insert_patient(patient)
    
    print("✓ Sample data created successfully!")

def reset_and_migrate():
    """Reset database and migrate from CSV"""
    
    db = DatabaseManager()
    
    print("Resetting database...")
    db.reset_database()
    print("✓ Database reset successfully!")
    
    # Check if CSV files exist
    csv_files_exist = (
        os.path.exists('data/doctors.csv') or
        os.path.exists('data/patients.csv') or
        os.path.exists('data/appointments.csv')
    )
    
    if csv_files_exist:
        migrate_csv_to_sqlite()
    else:
        print("\nNo CSV files found. Creating sample data...")
        create_sample_data()

if __name__ == '__main__':
    import sys
    
    if len(sys.argv) > 1 and sys.argv[1] == '--reset':
        reset_and_migrate()
    else:
        migrate_csv_to_sqlite()