# Student Attendance Management System

## Run it (open a terminal in this folder, where manage.py is)
1. Create a virtual environment: `python -m venv venv`
2. Activate it. Windows: `venv\Scripts\activate`. Mac/Linux: `source venv/bin/activate`
3. Install Django: `pip install -r requirements.txt`
4. Create the database: `python manage.py migrate`
5. Create the admin login: `python manage.py createsuperuser`
6. Start: `python manage.py runserver`, then open http://127.0.0.1:8000/

Needs Python 3.10 or newer. Bootstrap loads from the internet.
Run the tests with `python manage.py test`. Stop the server with Ctrl+C.

## What each file does
| File | Purpose |
|---|---|
| manage.py | Runs Django commands |
| requirements.txt | Lists what to install |
| attendance_project/settings.py | App list, database, time zone, login pages |
| attendance_project/urls.py | Main addresses, login and logout |
| attendance_project/wsgi.py | Entry point used by web servers |
| students/models.py | Student and Attendance tables |
| students/migrations/ | Instructions that create those tables |
| students/forms.py | Add/edit student form and its checks |
| students/views.py | The logic behind every page |
| students/urls.py | Connects addresses to views |
| students/admin.py | Shows the tables at /admin/ |
| students/templates/ | HTML pages (base.html holds the sidebar) |
| students/static/style.css | Blue and white theme |
| students/tests.py | Automatic checks |

## How it works (for your viva)
Browser -> urls.py -> views.py -> models.py (SQLite) -> template -> browser.

- One Student has many Attendance records (ForeignKey).
- Duplicates are blocked by a UniqueConstraint on (student, date), and saving uses update_or_create.
- Percentage = present days / recorded days x 100. No records shows 0%.
- "Working days" means days recorded for that student.

## Demo order
Log in, add 2-3 students, mark attendance, change one and save again, show the dashboard, then reports with a date filter.

## Common errors
- "No module named django": activate venv, then repeat step 3.
- "no such table": run step 4.
- "can't open file manage.py": use `cd` to enter this folder.
- PowerShell blocks activation: use Command Prompt instead.


## Deploy online for free (Render + Neon)

This project is prepared for Render. For persistent attendance data, use a
PostgreSQL database such as a free Neon project rather than the local SQLite
file. Free hosting/database quotas and terms can change.

1. Create a free GitHub account and a new repository.
2. Extract this ZIP and upload the contents of the `attendance_system` folder
   to the repository root. Do not upload `venv/`, `.env`, passwords, or secrets.
3. Create a free PostgreSQL project at Neon and copy its connection string
   (use the pooled connection string if Neon offers one).
4. In Render, choose New > Blueprint and connect the GitHub repository.
5. Render reads `render.yaml`. Set `DATABASE_URL` to the Neon connection
   string, and provide `ADMIN_USERNAME`, `ADMIN_EMAIL`, and `ADMIN_PASSWORD`
   as private environment-variable values. Keep `SECRET_KEY` private.
6. Deploy. The build installs dependencies, collects static files, runs
   migrations, and creates the initial admin account from those variables.
7. Open the public `.onrender.com` URL and log in with that admin account.

Local development still uses SQLite when DATABASE_URL is not set.

Important:
- Do not commit database passwords or secret keys to GitHub.
- Render free web services can sleep when idle and may have limited resources.
- Do not use temporary local storage for real attendance records.
- Check the current free-plan limits and terms of Render and Neon before use.
