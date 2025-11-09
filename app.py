"""
MediHelp+ Doctor Consultation Platform
A Flask-based web application for booking doctor appointments
Uses SQLite3 database for data storage
"""

from flask import Flask, render_template, request, redirect, url_for, session, flash
import os
from datetime import datetime
from database import db, hash_password, verify_password

app = Flask(__name__)
app.secret_key = os.environ.get('SESSION_SECRET', 'your-secret-key-here')

# Initialize database (will create if it doesn't exist)
# db is already imported from database module


# ==================== ROUTES ====================

@app.route('/')
def home():
    """Home page route - displays the main landing page"""
    stats = db.get_statistics()
    return render_template('home.html', stats=stats)


@app.route('/book-appointment', methods=['GET', 'POST'])
def book_appointment():
    """Appointment booking page"""
    if request.method == 'POST':
        # Get form data
        patient_name = request.form.get('patient_name')
        patient_email = request.form.get('patient_email')
        patient_phone = request.form.get('patient_phone')
        specialty = request.form.get('specialty')
        doctor_id = request.form.get('doctor_id')
        appointment_date = request.form.get('appointment_date')
        appointment_time = request.form.get('appointment_time')
        
        # Validate form data
        if not all([patient_name, patient_email, specialty, doctor_id, appointment_date, appointment_time]):
            flash('Please fill in all fields', 'error')
            return redirect(url_for('book_appointment'))
        
        # Get doctor details
        doctor = db.get_doctor_by_id(doctor_id)
        if not doctor:
            flash('Doctor not found', 'error')
            return redirect(url_for('book_appointment'))
        
        # Check if patient exists, if not create new patient
        patient = db.get_patient_by_email(patient_email)
        if not patient:
            patient_data = {
                'name': patient_name,
                'email': patient_email,
                'phone': patient_phone,
                'password': hash_password('password123')  # Default hashed password
            }
            patient_id = db.insert_patient(patient_data)
        else:
            patient_id = patient['patient_id']
        
        # Create appointment
        appointment_data = {
            'patient_id': patient_id,
            'patient_name': patient_name,
            'doctor_id': doctor_id,
            'doctor_name': doctor['name'],
            'specialty': specialty,
            'date': appointment_date,
            'time': appointment_time,
            'status': 'Confirmed'
        }
        appointment_id = db.insert_appointment(appointment_data)
        
        # Store appointment ID in session for confirmation page
        session['last_appointment_id'] = appointment_id
        
        flash('Appointment booked successfully!', 'success')
        return redirect(url_for('appointment_confirmation'))
    
    # GET request - show booking form
    doctors = db.get_all_doctors()
    specialties = db.get_unique_specialties()
    
    return render_template('book_appointment.html', doctors=doctors, specialties=specialties, today=datetime.now().strftime('%Y-%m-%d'))


@app.route('/appointment-confirmation')
def appointment_confirmation():
    """Show appointment confirmation details"""
    appointment_id = session.get('last_appointment_id')
    if not appointment_id:
        return redirect(url_for('home'))
    
    # Find the appointment
    appointment = db.get_appointment_by_id(appointment_id)
    
    return render_template('confirmation.html', appointment=appointment)


@app.route('/login/patient', methods=['GET', 'POST'])
def patient_login():
    """Patient login page"""
    if request.method == 'POST':
        email = request.form.get('email')
        password = request.form.get('password')
        
        # Check credentials against database
        patient = db.get_patient_by_email(email)
        
        if patient and verify_password(patient['password'], password):
            # Login successful - store in session
            session['patient_id'] = patient['patient_id']
            session['patient_name'] = patient['name']
            session['user_type'] = 'patient'
            flash('Login successful!', 'success')
            return redirect(url_for('patient_dashboard'))
        else:
            flash('Invalid email or password', 'error')
    
    return render_template('patient_login.html')


@app.route('/login/doctor', methods=['GET', 'POST'])
def doctor_login():
    """Doctor login page"""
    if request.method == 'POST':
        email = request.form.get('email')
        # Check if doctor exists in database
        doctors = db.get_all_doctors()
        doctor = None
        for doc in doctors:
            if doc['email'] == email:
                doctor = doc
                break
        
        if doctor:
            session['doctor_id'] = doctor['doctor_id']
            session['doctor_name'] = doctor['name']
            session['user_type'] = 'doctor'
            flash('Login successful!', 'success')
            return redirect(url_for('doctor_dashboard'))
        else:
            flash('Invalid email', 'error')
    
    return render_template('doctor_login.html')


@app.route('/patient/dashboard')
def patient_dashboard():
    """Patient dashboard showing their appointments"""
    if 'patient_id' not in session:
        flash('Please login first', 'error')
        return redirect(url_for('patient_login'))
    
    patient_id = session['patient_id']
    appointments = db.get_appointments_by_patient(patient_id)
    
    return render_template('patient_dashboard.html', 
                         appointments=appointments, 
                         patient_name=session.get('patient_name'))


@app.route('/doctor/dashboard')
def doctor_dashboard():
    """Doctor dashboard showing appointments for this doctor"""
    if 'doctor_id' not in session:
        flash('Please login first', 'error')
        return redirect(url_for('doctor_login'))
    
    doctor_id = session['doctor_id']
    appointments = db.get_appointments_by_doctor(doctor_id)
    
    return render_template('doctor_dashboard.html', 
                         appointments=appointments,
                         doctor_name=session.get('doctor_name'))


@app.route('/logout')
def logout():
    """Logout user by clearing session"""
    session.clear()
    flash('You have been logged out', 'success')
    return redirect(url_for('home'))


# ==================== RUN APPLICATION ====================

if __name__ == '__main__':
    # Run Flask app on port 5000
    app.run(host='0.0.0.0', port=5000, debug=True)
