# Student Management System

A comprehensive Django-based Student Management System (SMS) designed to manage student profiles, academic achievements, and performance analytics. The system features dual-database support (MySQL & MongoDB), role-based access control, and an AI-powered performance scoring system.

## 🚀 Features

### Core Functionalities
*   **Student Management:** Add, view, edit, and delete student profiles with details like Register No, Course, Batch, and Department.
*   **Achievement Tracking:** Record and categorize student achievements (Research, Sports, Technical, etc.) with proof uploads.
*   **Search:** Quick search functionality for students by name, register number, or course.

### 🔐 Role-Based Access
*   **Admin Dashboard:** Exclusive dashboard for Superusers.
    *   **Category Management:** Create and manage achievement categories (weighted for scoring).
    *   **Approval Workflow:** Review pending achievements with Approve/Reject actions.
    *   **Analytics:** View total stats for students, achievements, and approval status.
*   **Normal Dashboard:** Simplified view for standard users/staff.

### 🧠 AI Performance Score
*   **Dynamic Scoring:** Automatically calculates a 0-100 score for each student based on:
    *   **Category Weight:** (e.g., Research = 10 pts, Sports = 5 pts).
    *   **Status Multiplier:** (Approved = 100%, Pending = 50%, Rejected = 0%).
    *   **Quality Score:** Analyzes description length and keywords (e.g., "winner", "national").
*   **Performance Badges:** Auto-assigns badges:
    *   🏆 **Excellent** (85-100)
    *   🌟 **Very Good** (70-84)
    *   ⭐ **Average** (50-69)
    *   ⚠️ **Needs Improvement** (<50)

### 💾 Database Architecture
*   **Primary DB (MySQL):** Stores all relational data (Students, Users, Achievements).
*   **Secondary DB (MongoDB):** Configured for NoSQL data storage and future analytics scalability.

---

## 🛠️ Installation & Setup

### Prerequisites
*   Python 3.10+
*   MySQL Server (installed and running)
*   MongoDB (installed and running)

### 1. Clone the Repository
```bash
git clone <repository-url>
cd students_management
```

### 2. Create Virtual Environment
```bash
# Windows
python -m venv venv
venv\Scripts\activate

# Mac/Linux
python3 -m venv venv
source venv/bin/activate
```

### 3. Install Dependencies
```bash
pip install -r requirements.txt
# If requirements.txt is missing:
pip install django mysqlclient pymongo
```

### 4. Database Configuration
Ensure your MySQL and MongoDB services are running.

**MySQL Setup:**
Open `students_management/settings.py` and update the database credentials if they differ from the default:
```python
DATABASES = {
    'default': {
        'ENGINE': 'django.db.backends.mysql',
        'NAME': 'studentsDB',
        'USER': 'root',      # Your MySQL Username
        'PASSWORD': 'your_password',  # Your MySQL Password
        'HOST': 'localhost',
        'PORT': '3306',
    }
}
```

**Initialize Databases:**
Run the helper script to create the MySQL database if it doesn't exist:
```bash
python create_db.py
```

### 5. Run Migrations
Apply database schema to MySQL:
```bash
python manage.py makemigrations
python manage.py migrate
```

### 6. Create Superuser (Admin)
Create an admin account to access the dashboard:
```bash
python create_superuser.py
# Default credentials: username='admin', password='admin'
```

### 7. Populate Sample Data (Optional)
Generate realistic Indian student data and achievements:
```bash
python populate_students.py      # Adds 20 students
python populate_achievements.py  # Adds 40+ pending achievements
```

### 8. Run the Server
```bash
python manage.py runserver
```
Access the application at: `http://127.0.0.1:8000/`

---

## 📂 Project Structure

```
students_management/
├── students/               # Main Application App
│   ├── models.py           # Database Models (Student, Achievement, Category)
│   ├── views.py            # View Logic & Dashboard Controllers
│   ├── urls.py             # App-specific URL routing
│   └── templates/          # HTML Templates (Bootstrap 5)
├── students_management/    # Project Configuration
│   ├── settings.py         # DB, Apps, Middleware Config
│   └── urls.py             # Root URL routing
├── populate_students.py    # Script to generate sample students
├── populate_achievements.py # Script to generate achievements
├── migrate_to_mongo.py     # Script to sync MySQL data to MongoDB
├── manage.py               # Django Command-line Utility
└── db.sqlite3              # (Deprecated/Backup)
```

## 📸 Usage Guide

1.  **Login:** Use the Superuser credentials (`admin`/`admin`) to log in.
2.  **Dashboard:** You will be redirected to the **Admin Dashboard**.
3.  **Review Achievements:** Look for the **"Pending Approvals"** table. Click "Approve" or "Reject".
4.  **Manage Students:** Click "Students" in the sidebar to view the list. Use the search bar to find specific students.
5.  **View AI Score:** Click the "eye" icon on any student to view their **AI Performance Score Card**.
