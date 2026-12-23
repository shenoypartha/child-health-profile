# Children's Health Profile Management System

A beginner-friendly school project using Python Flask, HTML, CSS and SQLite.

## Important safety note
This is a classroom demonstration, not a real medical-record system. Use fictional sample names and values only. Do not enter or publish real children's names, health details, or other personal information. The app has no login or production security.

## 1. Install Python
Install Python 3 from https://www.python.org/downloads/ and enable "Add Python to PATH" during installation.

## 2. Open this folder in VS Code
Open the project folder in VS Code. Open Terminal > New Terminal.

## 3. Install Flask
Run:
```bash
python -m pip install -r requirements.txt
```

## 4. Start the website
Run:
```bash
python app.py
```
Open this address in your browser:
http://127.0.0.1:5000

## 5. Test the project
- Click Add Profile.
- Enter fictional demo details.
- Save the profile.
- Search by student name or class.
- Try Edit and Delete.

The database file `health_profiles.db` is created automatically in this folder.

## 6. Project explanation
- `app.py`: Python backend and database operations.
- `templates/`: HTML pages.
- `static/style.css`: website design.
- `health_profiles.db`: SQLite database created when the app starts.

## Hosting note
GitHub Pages hosts static files and does not run a Python Flask backend. A Flask app needs a Python web-hosting service. Do not publish this demo as a public health-record service. For a public school exhibition, use only fictional demo records and get teacher/parent approval before publishing.
