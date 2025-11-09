# MediHelp+ Doctor Consultation Platform
A Flask-based web application that clones the MediHelp+ doctor consultation platform. This project is designed for college presentation and focuses on demonstrating Python programming skills with file handling, web development, and clean code practices.

## Purpose
- College project worth 100 marks
- Demonstrates Python-centric web development
- Shows proficiency in Flask framework, CSV file handling, and web design

## Technology Stack
- **Backend**: Python 3.11, Flask
- **Frontend**: HTML5, Jinja2 Templates, CSS3
- **Data Storage**: CSV files (doctors.csv, patients.csv, appointments.csv)
- **Session Management**: Flask sessions

## Project Structure
```
├── app.py                      # Main Flask application with all routes
├── data/
│   ├── doctors.csv            # Doctor information storage
│   ├── patients.csv           # Patient accounts storage
│   └── appointments.csv       # Appointment records storage
├── templates/
│   ├── base.html              # Base template with navigation
│   ├── home.html              # Homepage with hero, categories, testimonials
│   ├── book_appointment.html  # Appointment booking form
│   ├── confirmation.html      # Booking confirmation page
│   ├── patient_login.html     # Patient login
│   ├── doctor_login.html      # Doctor login
│   ├── patient_dashboard.html # Patient appointments view
│   └── doctor_dashboard.html  # Doctor appointments view
└── static/
    └── css/
        └── style.css          # Custom CSS matching original design

## Key Features

### 1. Home Page
- Hero section with gradient background
- 9 healthcare service categories
- Statistics display (doctors, patients, availability)
- Patient testimonials section
- Media trust badges
- FAQ accordion

### 2. Appointment Booking System
- Multi-step form with patient information
- Specialty selection with doctor filtering
- Date and time selection
- CSV-based data storage
- Automatic patient creation if new
- Confirmation page with appointment details

### 3. Authentication System
- Patient login with email/password (CSV-based)
- Doctor login with email (simplified)
- Session management using Flask sessions
- Separate dashboards for patients and doctors

### 4. Dashboard Features
- Patient dashboard: View all appointments
- Doctor dashboard: View patient appointments
- Appointment details with status

## Python Programming Concepts Demonstrated

### CSV File Handling
- **read_csv()**: Reads CSV files into list of dictionaries
- **write_csv()**: Writes complete data to CSV
- **append_csv()**: Adds new rows to existing CSV files
- File operations with proper error handling

### Flask Framework
- Route definitions with `@app.route()`
- GET and POST request handling
- Template rendering with Jinja2
- Session management for authentication
- Flash messages for user feedback
- URL generation with `url_for()`

### Data Processing
- Filtering doctors by specialty
- Searching for patients by email
- ID generation for appointments and patients
- Data validation and error handling

### Functions Implemented
1. `get_all_doctors()` - Retrieve all doctors from CSV
2. `get_doctor_by_id()` - Find specific doctor
3. `get_doctors_by_specialty()` - Filter by specialty
4. `get_patient_by_email()` - Patient lookup
5. `save_appointment()` - Create new appointment
6. `save_patient()` - Register new patient
7. `get_patient_appointments()` - Get patient's appointment history
8. `get_statistics()` - Calculate platform statistics

## How to Run
1. The Flask server starts automatically on port 5000
2. Navigate to the webview to see the application
3. Use the navigation to explore different features

## Demo Credentials

### Patient Login
- Email: john.smith@email.com
- Password: password123

### Doctor Login
- Email: sarah.johnson@medicare.com (or any doctor email from doctors.csv)

## Code Organization
- **Clean separation of concerns**: CSV functions, helper functions, and routes
- **Detailed comments**: Every function and major code block is commented
- **Readable variable names**: Descriptive names throughout
- **Error handling**: Graceful handling of missing files and invalid data

## Design Features
- Responsive layout that works on mobile and desktop
- Purple/blue gradient theme matching original site
- Smooth transitions and hover effects
- Professional UI with modern design patterns
- Accessible form elements with clear labels

## Recent Changes
- **2025-10-27**: Initial project creation
  - Set up Flask application structure
  - Created CSV data files with sample data
  - Built all HTML templates with Jinja2
  - Implemented custom CSS matching original design
  - Added appointment booking and authentication flows
  - Configured Flask workflow for automatic server startup
  
- **2025-10-27**: Security and Bug Fixes (Post-Architect Review)
  - Implemented SHA-256 password hashing for security
  - Fixed CSV append function to auto-write headers for new/empty files
  - Fixed JavaScript filterDoctors() function for specialty-based doctor filtering
  - Created demo_csv_operations.py for professor demonstration
  - Added comprehensive README.md with presentation tips

## Future Enhancements (Post-MVP)
- Add appointment cancellation feature
- Implement password hashing for security
- Add email notifications using smtplib
- Create admin dashboard for managing system
- Add prescription management
- Export appointments to PDF using ReportLab

## Presentation Tips
1. Start by showing the homepage and explaining the design
2. Demonstrate appointment booking flow with CSV file updates
3. Show the CSV files before and after booking to prove data persistence
4. Explain the Python file handling functions with code examples
5. Login as patient to show dashboard with appointments
6. Login as doctor to show their perspective
7. Emphasize the clean, well-commented Python code
8. Highlight the separation between data, logic, and presentation
