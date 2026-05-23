# Anti-unemployment 🏢

A **Flask-based Job Portal** that allows users to sign up, log in, post jobs, browse available opportunities, and apply for positions.  
The system integrates **MongoDB** for persistence, **Flask-Bcrypt** for secure password hashing, and provides both **web pages** and **API endpoints**.

---

## 🔧 System Overview

- **Authentication**
  - Users can sign up with email and password.
  - Passwords are securely hashed using **Flask-Bcrypt**.
  - Session management handled by Flask’s built-in session system.

- **Job Management**
  - Admin or logged-in users can post new jobs.
  - Default jobs are seeded into the database if empty.
  - Each job includes title, company, location, salary, description, and posted_by.

- **Applications**
  - Users can apply to jobs by submitting name, email, and resume.
  - Applications are stored in MongoDB with job references.

- **Frontend Pages**
  - `index.html` → Home page
  - `signup.html` → User registration
  - `login.html` → User login
  - `add_job.html` → Add new job
  - `find_job.html` → Search jobs
  - `apply.html` → Apply for a job
  - `about.html` → About page
  - `job_details.html` → Detailed view of a job

- **API**
  - `/api/jobs` → Returns JSON list of jobs with basic details

---


---

## ⚙️ Technology Stack

- **Backend:** Flask (Python)
- **Database:** MongoDB
- **Security:** Flask-Bcrypt for password hashing
- **Frontend:** Jinja2 templates (HTML/CSS/JS)
- **Data Models:**
  - `users` → Stores user credentials
  - `jobs` → Stores job postings
  - `applications` → Stores job applications

---

##  Key Functionalities

- **Signup/Login**
  - Secure user registration and login
  - Prevents duplicate accounts

- **Job Posting**
  - Logged-in users can add jobs
  - Jobs linked to the posting user

- **Job Browsing**
  - Jobs displayed on frontend
  - API endpoint provides JSON for integration

- **Job Application**
  - Users can apply to jobs with personal details and resume
  - Applications stored with job references

---

##  Minimal Setup Commands

```bash
# Install dependencies
pip install flask flask-bcrypt pymongo

# Run the application
python app.py

MongoDB must be running locally at:
mongodb://localhost:27017/



Example API Response
GET /api/jobs
[
  {
    "_id": "664f1c2e9a1b2c3d4e5f6a7b",
    "title": "Software Engineer",
    "company": "TechCorp",
    "location": "Bangalore",
    "salary": "8 LPA",
    "description": "Develop web applications"
  },
  {
    "_id": "664f1c2e9a1b2c3d4e5f6a7c",
"title": "Data Analyst",
    "company": "DataWorks",
    "location": "Mangalore",
    "salary": "6 LPA",
    "description": "Analyze datasets"
  }
]

    




