"""
MediHelp+ Database Module
SQLite3 database operations for the doctor consultation platform
"""

import sqlite3
import os
from datetime import datetime
import hashlib
from contextlib import contextmanager

# Database file path
DATABASE_FILE = 'medicare.db'

class DatabaseManager:
    """Centralized database management class"""
    
    def __init__(self, db_path=DATABASE_FILE):
        self.db_path = db_path
        self.init_database()
    
    def get_connection(self):
        """Create a database connection"""
        conn = sqlite3.connect(self.db_path)
        conn.row_factory = sqlite3.Row  # Enable column access by name
        return conn
    
    @contextmanager
    def get_db_connection(self):
        """Context manager for database connections"""
        conn = self.get_connection()
        try:
            yield conn
        finally:
            conn.close()
    
    def init_database(self):
        """Initialize database with all required tables"""
        with self.get_db_connection() as conn:
            cursor = conn.cursor()
            
            # Create doctors table
            cursor.execute('''
                CREATE TABLE IF NOT EXISTS doctors (
                    doctor_id INTEGER PRIMARY KEY AUTOINCREMENT,
                    name TEXT NOT NULL,
                    specialty TEXT NOT NULL,
                    email TEXT UNIQUE NOT NULL,
                    phone TEXT NOT NULL,
                    availability TEXT NOT NULL
                )
            ''')
            
            # Create patients table
            cursor.execute('''
                CREATE TABLE IF NOT EXISTS patients (
                    patient_id INTEGER PRIMARY KEY AUTOINCREMENT,
                    name TEXT NOT NULL,
                    email TEXT UNIQUE NOT NULL,
                    phone TEXT NOT NULL,
                    password TEXT NOT NULL
                )
            ''')
            
            # Create appointments table
            cursor.execute('''
                CREATE TABLE IF NOT EXISTS appointments (
                    appointment_id INTEGER PRIMARY KEY AUTOINCREMENT,
                    patient_id INTEGER NOT NULL,
                    patient_name TEXT NOT NULL,
                    doctor_id INTEGER NOT NULL,
                    doctor_name TEXT NOT NULL,
                    specialty TEXT NOT NULL,
                    date TEXT NOT NULL,
                    time TEXT NOT NULL,
                    status TEXT NOT NULL DEFAULT 'Confirmed',
                    created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP,
                    FOREIGN KEY (patient_id) REFERENCES patients (patient_id),
                    FOREIGN KEY (doctor_id) REFERENCES doctors (doctor_id)
                )
            ''')
            
            conn.commit()
    
    # ==================== DOCTOR OPERATIONS ====================
    
    def get_all_doctors(self):
        """Get all doctors from database"""
        with self.get_db_connection() as conn:
            cursor = conn.cursor()
            cursor.execute('SELECT * FROM doctors ORDER BY name')
            return [dict(row) for row in cursor.fetchall()]
    
    def get_doctor_by_id(self, doctor_id):
        """Find a specific doctor by their ID"""
        with self.get_db_connection() as conn:
            cursor = conn.cursor()
            cursor.execute('SELECT * FROM doctors WHERE doctor_id = ?', (doctor_id,))
            row = cursor.fetchone()
            return dict(row) if row else None
    
    def get_doctors_by_specialty(self, specialty):
        """Filter doctors by specialty"""
        with self.get_db_connection() as conn:
            cursor = conn.cursor()
            cursor.execute('SELECT * FROM doctors WHERE specialty = ? ORDER BY name', (specialty,))
            return [dict(row) for row in cursor.fetchall()]
    
    def get_unique_specialties(self):
        """Get all unique specialties"""
        with self.get_db_connection() as conn:
            cursor = conn.cursor()
            cursor.execute('SELECT DISTINCT specialty FROM doctors ORDER BY specialty')
            return [row[0] for row in cursor.fetchall()]
    
    def insert_doctor(self, doctor_data):
        """Insert a new doctor"""
        with self.get_db_connection() as conn:
            cursor = conn.cursor()
            cursor.execute('''
                INSERT INTO doctors (name, specialty, email, phone, availability)
                VALUES (?, ?, ?, ?, ?)
            ''', (doctor_data['name'], doctor_data['specialty'], 
                  doctor_data['email'], doctor_data['phone'], doctor_data['availability']))
            conn.commit()
            return cursor.lastrowid
    
    # ==================== PATIENT OPERATIONS ====================
    
    def get_patient_by_email(self, email):
        """Find patient by email address"""
        with self.get_db_connection() as conn:
            cursor = conn.cursor()
            cursor.execute('SELECT * FROM patients WHERE email = ?', (email,))
            row = cursor.fetchone()
            return dict(row) if row else None
    
    def get_patient_by_id(self, patient_id):
        """Find patient by ID"""
        with self.get_db_connection() as conn:
            cursor = conn.cursor()
            cursor.execute('SELECT * FROM patients WHERE patient_id = ?', (patient_id,))
            row = cursor.fetchone()
            return dict(row) if row else None
    
    def insert_patient(self, patient_data):
        """Insert a new patient"""
        with self.get_db_connection() as conn:
            cursor = conn.cursor()
            cursor.execute('''
                INSERT INTO patients (name, email, phone, password)
                VALUES (?, ?, ?, ?)
            ''', (patient_data['name'], patient_data['email'], 
                  patient_data['phone'], patient_data['password']))
            conn.commit()
            return cursor.lastrowid
    
    def update_patient_password(self, patient_id, new_password):
        """Update patient password"""
        with self.get_db_connection() as conn:
            cursor = conn.cursor()
            cursor.execute('UPDATE patients SET password = ? WHERE patient_id = ?', 
                         (new_password, patient_id))
            conn.commit()
            return cursor.rowcount > 0
    
    # ==================== APPOINTMENT OPERATIONS ====================
    
    def get_all_appointments(self):
        """Get all appointments"""
        with self.get_db_connection() as conn:
            cursor = conn.cursor()
            cursor.execute('''
                SELECT * FROM appointments 
                ORDER BY date, time
            ''')
            return [dict(row) for row in cursor.fetchall()]
    
    def get_appointments_by_patient(self, patient_id):
        """Get all appointments for a specific patient"""
        with self.get_db_connection() as conn:
            cursor = conn.cursor()
            cursor.execute('''
                SELECT * FROM appointments 
                WHERE patient_id = ? 
                ORDER BY date, time
            ''', (patient_id,))
            return [dict(row) for row in cursor.fetchall()]
    
    def get_appointments_by_doctor(self, doctor_id):
        """Get all appointments for a specific doctor"""
        with self.get_db_connection() as conn:
            cursor = conn.cursor()
            cursor.execute('''
                SELECT * FROM appointments 
                WHERE doctor_id = ? 
                ORDER BY date, time
            ''', (doctor_id,))
            return [dict(row) for row in cursor.fetchall()]
    
    def get_appointment_by_id(self, appointment_id):
        """Get appointment by ID"""
        with self.get_db_connection() as conn:
            cursor = conn.cursor()
            cursor.execute('SELECT * FROM appointments WHERE appointment_id = ?', (appointment_id,))
            row = cursor.fetchone()
            return dict(row) if row else None
    
    def insert_appointment(self, appointment_data):
        """Insert a new appointment"""
        with self.get_db_connection() as conn:
            cursor = conn.cursor()
            cursor.execute('''
                INSERT INTO appointments 
                (patient_id, patient_name, doctor_id, doctor_name, specialty, date, time, status)
                VALUES (?, ?, ?, ?, ?, ?, ?, ?)
            ''', (appointment_data['patient_id'], appointment_data['patient_name'],
                  appointment_data['doctor_id'], appointment_data['doctor_name'],
                  appointment_data['specialty'], appointment_data['date'], 
                  appointment_data['time'], appointment_data.get('status', 'Confirmed')))
            conn.commit()
            return cursor.lastrowid
    
    def update_appointment_status(self, appointment_id, status):
        """Update appointment status"""
        with self.get_db_connection() as conn:
            cursor = conn.cursor()
            cursor.execute('UPDATE appointments SET status = ? WHERE appointment_id = ?', 
                         (status, appointment_id))
            conn.commit()
            return cursor.rowcount > 0
    
    def delete_appointment(self, appointment_id):
        """Delete an appointment"""
        with self.get_db_connection() as conn:
            cursor = conn.cursor()
            cursor.execute('DELETE FROM appointments WHERE appointment_id = ?', (appointment_id,))
            conn.commit()
            return cursor.rowcount > 0
    
    # ==================== STATISTICS ====================
    
    def get_statistics(self):
        """Get platform statistics"""
        with self.get_db_connection() as conn:
            cursor = conn.cursor()
            
            cursor.execute('SELECT COUNT(*) as count FROM doctors')
            total_doctors = cursor.fetchone()[0]
            
            cursor.execute('SELECT COUNT(*) as count FROM patients')
            total_patients = cursor.fetchone()[0]
            
            cursor.execute('SELECT COUNT(*) as count FROM appointments')
            total_appointments = cursor.fetchone()[0]
            
            return {
                'total_doctors': total_doctors,
                'total_patients': total_patients,
                'total_appointments': total_appointments
            }
    
    # ==================== UTILITY FUNCTIONS ====================
    
    def check_database_exists(self):
        """Check if database file exists"""
        return os.path.exists(self.db_path)
    
    def reset_database(self):
        """Reset database by deleting and recreating"""
        if self.check_database_exists():
            os.remove(self.db_path)
        self.init_database()
    
    def close_connection(self, conn):
        """Close database connection"""
        if conn:
            conn.close()


# ==================== PASSWORD HASHING FUNCTIONS ====================

def hash_password(password):
    """Hash a password using SHA-256"""
    return hashlib.sha256(password.encode()).hexdigest()


def verify_password(stored_password, provided_password):
    """Verify a password against stored hash"""
    # Check if stored password is already hashed (64 chars for SHA-256)
    if len(stored_password) == 64:
        return stored_password == hash_password(provided_password)
    else:
        # For backward compatibility with plain text passwords in demo
        return stored_password == provided_password


# Create global database instance
db = DatabaseManager()