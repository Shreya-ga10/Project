# College Management System
Local educational project using HTML, CSS, JavaScript, Python Flask and SQLite.

## Run
1. Install Python 3.10 or newer.
2. Open a terminal in this folder.
3. Run `python -m venv .venv`.
4. Activate: Windows `.venv\Scripts\activate` or macOS/Linux `source .venv/bin/activate`.
5. Run `pip install -r requirements.txt`.
6. Run `python app.py`.
7. Open http://127.0.0.1:5000 in your browser.

The database is created automatically on first run. Add students before attendance or fees. Dashboard counts records. Each module supports add, list, edit, delete and client-side search. Attendance allows one record per student per date. Deleting a student also deletes their attendance and fee records.

## Scope
This is a local demonstration project, not a production system. It has no authentication, role permissions, CSRF protection or deployment hardening. Do not expose it publicly or use real student data without adding those protections. Course is a text field on student records; the course catalog is managed separately.
