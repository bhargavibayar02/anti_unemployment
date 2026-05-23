from flask import Flask, request, session, jsonify, render_template
from flask_bcrypt import Bcrypt
from pymongo import MongoClient
from bson.objectid import ObjectId
import os

app = Flask(__name__)
app.secret_key = os.getenv("SECRET_KEY", "fallbacksecret")
bcrypt = Bcrypt(app)

# Local MongoDB connection
client = MongoClient("mongodb://localhost:27017/")
db = client["Employee"]
users = db["users"]
jobs = db["jobs"]
applications = db["applications"]

# Insert default jobs if empty
if jobs.count_documents({}) == 0:
    default_jobs = [
        {"title": "Software Engineer", "company": "TechCorp", "location": "Bangalore", "salary": "8 LPA", "description": "Develop web applications", "posted_by": "admin"},
        {"title": "Data Analyst", "company": "DataWorks", "location": "Mangalore", "salary": "6 LPA", "description": "Analyze datasets", "posted_by": "admin"},
        {"title": "UI Designer", "company": "DesignHub", "location": "Mumbai", "salary": "7 LPA", "description": "Create user interfaces", "posted_by": "admin"},
        {"title": "Backend Developer", "company": "CodeBase", "location": "Hyderabad", "salary": "9 LPA", "description": "Build scalable backend APIs", "posted_by": "admin"},
        {"title": "Frontend Developer", "company": "PixelSoft", "location": "Delhi", "salary": "7 LPA", "description": "Design responsive web interfaces", "posted_by": "admin"},
        {"title": "Cloud Engineer", "company": "Cloudify", "location": "Pune", "salary": "10 LPA", "description": "Manage cloud infrastructure", "posted_by": "admin"},
        {"title": "DevOps Engineer", "company": "OpsHub", "location": "Chennai", "salary": "9 LPA", "description": "Automate CI/CD pipelines", "posted_by": "admin"},
        {"title": "Cybersecurity Analyst", "company": "SecureNet", "location": "Noida", "salary": "8 LPA", "description": "Monitor and secure systems", "posted_by": "admin"},
        {"title": "AI Engineer", "company": "DeepVision", "location": "Bangalore", "salary": "12 LPA", "description": "Develop AI/ML models", "posted_by": "admin"},
        {"title": "Mobile App Developer", "company": "AppWorks", "location": "Kolkata", "salary": "7 LPA", "description": "Build Android/iOS apps", "posted_by": "admin"},
        {"title": "Product Manager", "company": "InnovateX", "location": "Mumbai", "salary": "15 LPA", "description": "Lead product development", "posted_by": "admin"},
        {"title": "QA Engineer", "company": "TestLab", "location": "Pune", "salary": "6 LPA", "description": "Ensure software quality", "posted_by": "admin"},
        {"title": "Business Analyst", "company": "BizSolutions", "location": "Delhi", "salary": "8 LPA", "description": "Bridge business and tech teams", "posted_by": "admin"},
        {"title": "HR Specialist", "company": "PeopleFirst", "location": "Chennai", "salary": "6 LPA", "description": "Manage recruitment and HR policies", "posted_by": "admin"},
        {"title": "Marketing Executive", "company": "BrandBoost", "location": "Hyderabad", "salary": "7 LPA", "description": "Plan and execute campaigns", "posted_by": "admin"},
        {"title": "Sales Manager", "company": "GrowthCorp", "location": "Bangalore", "salary": "12 LPA", "description": "Drive sales and revenue", "posted_by": "admin"},
        {"title": "Content Writer", "company": "WriteHub", "location": "Mangalore", "salary": "5 LPA", "description": "Create engaging content", "posted_by": "admin"},
        {"title": "Graphic Designer", "company": "CreativeWorks", "location": "Delhi", "salary": "6 LPA", "description": "Design visuals and branding", "posted_by": "admin"}
    ]
    jobs.insert_many(default_jobs)

# Routes
@app.route("/")
def index():
    return render_template("index.html")

@app.route("/signup")
def signup_page():
    return render_template("signup.html")

@app.route("/login")
def login_page():
    return render_template("login.html")

@app.route("/add_job")
def add_job_page():
    return render_template("add_job.html")

@app.route("/find_job")
def find_job_page():
    return render_template("find_job.html")

@app.route("/apply")
def apply_page():
    return render_template("apply.html")

@app.route("/about")
def about_page():
    return render_template("about.html")

@app.route("/job/<job_id>")
def job_detail(job_id):
    job = jobs.find_one({"_id": ObjectId(job_id)})
    if not job:
        return "Job not found", 404
    job["_id"] = str(job["_id"])
    return render_template("job_details.html", job=job)

# API endpoint
@app.route("/api/jobs")
def api_jobs():
    job_list = list(jobs.find({}, {"title":1, "company":1, "location":1, "salary":1, "description":1}))
    for job in job_list:
        job["_id"] = str(job["_id"])
    return jsonify(job_list)

# Signup
@app.route("/signup", methods=["POST"])
def signup():
    email = request.form["email"]
    password = request.form["password"]
    if users.find_one({"email": email}):
        return "User already exists", 400
    hashed_pw = bcrypt.generate_password_hash(password).decode("utf-8")
    users.insert_one({"email": email, "password": hashed_pw})
    return "Signup successful", 200

# Login
@app.route("/login", methods=["POST"])
def login():
    email = request.form["email"]
    password = request.form["password"]
    user = users.find_one({"email": email})
    if user and bcrypt.check_password_hash(user["password"], password):
        session["user"] = user["email"]
        return "Login successful", 200
    return "Invalid credentials", 401

# Add Job
@app.route("/add_job", methods=["POST"])
def add_job():
    job = {
        "title": request.form["title"],
        "company": request.form["company"],
        "location": request.form["location"],
        "salary": request.form["salary"],
        "description": request.form["description"],
        "posted_by": session.get("user", "anonymous")
    }
    jobs.insert_one(job)
    return "Job added successfully", 200

# Apply
@app.route("/apply/<job_id>", methods=["POST"])
def apply(job_id):
    job = jobs.find_one({"_id": ObjectId(job_id)})
    if not job:
        return "Job not found", 404
    applications.insert_one({
        "name": request.form["name"],
        "email": request.form["email"],
        "resume": request.form["resume"],
        "job_id": job_id,
        "job_title": job["title"],
        "company": job["company"]
    })
    return "Application submitted", 200

if __name__ == "__main__":
    app.run(debug=True)