# Sports Turf Booking System

A modern Flask-based web application for booking sports turfs (such as Cricket and Football). It features user authentication, role-based dashboards (for Users and Owners), and real-time slot scheduling.

## Features

- **User Authentication**: Secure register and login functionality powered by `Flask-Login` and password hashing with `Werkzeug`.
- **Role-based Access**:
  - **User (Player)**: Can book cricket/football turf slots, check slot availability (for today and tomorrow between 6:00 AM and 11:00 PM), and view active bookings.
  - **Owner**: Can access an owner dashboard to view and manage all bookings across all sports.
- **Auto Database Initialization**: SQLite database is automatically generated and configured on the first run.

---

## File Structure

The project has the following main files:
- [app.py](file:///c:/Users/HP/.gemini/antigravity/scratch/sports_turf_app/app.py): The main application file containing server logic, routing, configuration, and helpers.
- [models.py](file:///c:/Users/HP/.gemini/antigravity/scratch/sports_turf_app/models.py): Defines the database schema and models for `User` and `Booking` using `Flask-SQLAlchemy`.
- [requirements.txt](file:///c:/Users/HP/.gemini/antigravity/scratch/sports_turf_app/requirements.txt): Lists Python dependencies required to run the application.

---

## Prerequisites

Make sure you have **Python 3.7+** installed on your system. You can verify your Python version by running:

```bash
python --version
```

---

## Installation & Setup

Follow these steps to set up and run the application:

### 1. Set Up a Virtual Environment (Recommended)
It is recommended to run the app in a virtual environment to isolate the project's dependencies:

**On Windows:**
```powershell
python -m venv venv
.\venv\Scripts\activate
```

**On macOS/Linux:**
```bash
python3 -m venv venv
source venv/bin/activate
```

### 2. Install Dependencies
Install all the required Python packages using `pip`:

```bash
pip install -r requirements.txt
```

This installs:
- `Flask`: The core web framework.
- `Flask-SQLAlchemy`: Database ORM integration.
- `Flask-Login`: Session management and user authentications.

---

## How to Run

1. Run the Flask application script:
   ```bash
   python app.py
   ```
2. The application will initialize the SQLite database file (`instance/database.db`) if it doesn't already exist.
3. Open your web browser and navigate to:
   ```
   http://127.0.0.1:5000/
   ```

---

## How to Test/Use the Application

1. **Access the Landing Page**: You will see options to explore or log in/register.
2. **Register a Player/User**:
   - Click **Register** on the auth page.
   - Choose **User (Book a Turf)** under "Account Type".
   - Fill in details (Name, Gender, Phone, Email, Password).
   - Once logged in, go to the booking page, select **Cricket** or **Football**, pick an available time slot, and book it.
3. **Register a Turf Owner**:
   - Log out, go to register again, and choose **Owner (Manage Turf)**.
   - Fill in details and register.
   - Once logged in, you will be redirected to the **Owner Dashboard** at `/owner/dashboard` showing a table of all active bookings.
