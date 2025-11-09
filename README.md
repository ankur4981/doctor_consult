# MediHelp+ Doctor Consultation Platform

## College Project - Python Web Application

A comprehensive Flask-based doctor consultation platform that demonstrates Python programming skills, SQLite3 database operations, web development, and clean code practices.

---

## 🎯 Project Overview

This project clones the MediHelp+ online doctor consultation platform using **Python** as the primary language. It showcases:

- **Python Flask** web framework
- **SQLite3 database operations** for data storage
- **HTML/CSS** for responsive frontend
- **Jinja2** templating engine
- **Session management** for authentication
- **Clean, well-commented code** easy to explain

---

## 🚀 Quick Start

### Running the Application

1.  The Flask server starts automatically when you open this Repl
2.  Click the **Webview** to see the application
3.  The app runs on `http://localhost:5000`

### Alternative: Manual Start

```bash
python app.py
```

---

## 📁 Project Structure

```
├── app.py                          # Main Flask application (ALL Python logic here)
├── database.py                     # SQLite3 database operations and CRUD functions
├── data/
│   ├── doctors.csv                 # Original CSV files (backup)
│   ├── patients.csv                
│   └── appointments.csv            
├── templates/
│   ├── base.html                  # Base template with navigation
│   ├── home.html                  # Homepage
│   ├── book_appointment.html      # Booking form
│   ├── confirmation.html          # Booking confirmation
│   ├── patient_login.html         # Patient login page
│   ├── doctor_login.html          # Doctor login page
│   ├── patient_dashboard.html     # Patient's appointments
│   └── doctor_dashboard.html      # Doctor's appointments
├── static/
│   └── css/
│       └── style.css              # Custom styling
├── migrate_to_sqlite.py           # Migration script from CSV to SQLite3
└── README.md                      # This file
```

---

## 🌊 Data Flow Diagram

```mermaid
graph TD
    A[User (Patient/Doctor)] -- Interacts with --> B{Browser};
    B -- HTTP Request (GET/POST) --> C{Flask Application (app.py)};
    C -- Calls DB functions --> D[Database Manager (database.py)];
    D -- Executes SQL queries --> E[(SQLite3 Database medicare.db)];
    E -- Returns data --> D;
    D -- Returns data --> C;
    C -- Renders template with data --> F[HTML Templates (Jinja2)];
    F -- Rendered HTML --> B;
    B -- Displays page --> A;
```

---

## 🎓 For Professor Presentation

### Key Features to Demonstrate

1.  **Homepage**
    -   Hero section with gradient
    -   Healthcare categories
    -   Statistics (pulled from SQLite3 database)
    -   Patient testimonials
    -   FAQ accordion

2.  **Appointment Booking System**
    -   Multi-step form
    -   Doctor filtering by specialty
    -   Data saved to SQLite3 database
    -   Automatic patient creation
    -   Confirmation page

3.  **Authentication**
    -   Patient login (SQLite3-based)
    -   Doctor login
    -   Password hashing with SHA-256
    -   Session management

4.  **Dashboards**
    -   Patient: View all appointments
    -   Doctor: View patient appointments

### Demo Credentials

**Patient Login:**
-   Email: `john.smith@email.com`
-   Password: `password123`

**Doctor Login:**
-   Email: `sarah.johnson@medicare.com` (or any doctor email)

---

## 💻 Python Concepts Demonstrated

### 1. SQLite3 Database Operations

```python
# database.py

class DatabaseManager:
    def __init__(self, db_file):
        self.db_file = db_file

    def create_connection(self):
        return sqlite3.connect(self.db_file)

    def get_all_doctors(self):
        with self.create_connection() as conn:
            conn.row_factory = sqlite3.Row
            cursor = conn.cursor()
            cursor.execute('SELECT * FROM doctors')
            return [dict(row) for row in cursor.fetchall()]

    def insert_appointment(self, data):
        with self.create_connection() as conn:
            cursor = conn.cursor()
            cursor.execute('''
                INSERT INTO appointments (patient_id, doctor_id, date, time, status)
                VALUES (?, ?, ?, ?, ?)
            ''', (data['patient_id'], data['doctor_id'], data['date'], data['time'], data['status']))
            conn.commit()
            return cursor.lastrowid
```

### 2. Flask Web Framework

```python
# Route definition
@app.route('/')
def home():
    stats = db.get_statistics()
    return render_template('home.html', stats=stats)

# Form handling (GET and POST)
@app.route('/book-appointment', methods=['GET', 'POST'])
def book_appointment():
    if request.method == 'POST':
        # Get form data
        patient_name = request.form.get('patient_name')
        # Process and save to database
        db.insert_appointment(appointment_data)
        return redirect(url_for('confirmation'))
    
    # Show form
    return render_template('book_appointment.html')
```

### 3. Password Security

```python
import hashlib

def hash_password(password):
    """Hash password using SHA-256"""
    return hashlib.sha256(password.encode()).hexdigest()

def verify_password(stored_password, provided_password):
    """Verify password against stored hash"""
    if len(stored_password) == 64:  # SHA-256 hash length
        return stored_password == hash_password(provided_password)
    return stored_password == provided_password
```

---

## 🧪 Testing the Application

### Test the Web Application

1.  **Book an Appointment**
    -   Navigate to "Book Appointment"
    -   Fill in patient details
    -   Select specialty and doctor
    -   Choose date and time
    -   Submit and verify confirmation page
    -   Check the `medicare.db` file to see the new entry

2.  **Login as Patient**
    -   Use demo credentials
    -   View appointments in dashboard
    -   Verify data matches the database

3.  **Login as Doctor**
    -   Use any doctor email from the database
    -   View patient appointments

---

## 🎨 Design Features

-   **Responsive Layout**: Works on desktop and mobile
-   **Purple/Blue Gradient Theme**: Matches original MediHelp+ site
-   **Professional UI**: Clean, modern design
-   **Smooth Animations**: Hover effects and transitions
-   **User-Friendly Forms**: Clear labels and validation

---

## 🔑 Key Python Functions

| Function | Purpose |
|---|---|
| `db.create_connection()` | Create a connection to the SQLite3 database |
| `db.get_all_doctors()` | Retrieve all doctors |
| `db.get_doctor_by_id()` | Find specific doctor |
| `db.insert_appointment()` | Create new appointment |
| `db.insert_patient()` | Register new patient |
| `db.get_statistics()` | Calculate system stats |
| `hash_password()` | Secure password hashing |
| `verify_password()` | Password verification |

---

## 🎯 Presentation Tips

1.  **Show the Web Application**
    -   Navigate through homepage
    -   Demonstrate booking flow
    -   Show the database before/after booking

2.  **Explain the Code**
    -   Open `app.py` and `database.py`
    -   Walk through a route (e.g., `/book-appointment`)
    -   Show how form data → Python → SQLite3
    -   Explain session management

3.  **Highlight Python Skills**
    -   Database operations with `sqlite3`
    -   Data structures (lists, dictionaries)
    -   Functions and code organization
    -   Security (password hashing)

---

## 🚀 Future Enhancements

-   Email notifications using `smtplib`
-   Appointment cancellation feature
-   Admin dashboard
-   Prescription management
-   PDF report generation with ReportLab
-   Real video consultation integration

---

## 📝 Credits

**Student Project** - Built with Python, Flask, HTML, and CSS
**Inspired by**: MediHelp+ online consultation platform
**Purpose**: College demonstration of Python programming skills

---

## ⚡ Quick Reference

### Start the Server

```bash
python app.py
```

### Access Application

-   URL: `http://localhost:5000`
-   Or click the Webview pane

---

**Good luck with your presentation! 🎓**
