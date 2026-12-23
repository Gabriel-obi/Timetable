# Django Timetable Application

A Django MVP for viewing weekly class timetables and managing timetable entries, courses, venues, departments, and levels.

## Features

- Monday-to-Friday timetable view
- Course code and title
- Lecture venue and scheduled time
- Department and level filters
- Conflict prevention for overlapping classes in the same venue
- Staff-only create, edit, and delete operations
- Django Admin CRUD for departments, courses, venues, and timetable entries

## Windows Startup Instructions

### 1. Open the project

Open PowerShell or VS Code Terminal and change to the project directory:

```powershell
cd C:\Timetable\django-timetable-app
```

### 2. Activate the virtual environment

```powershell
.\.venv\Scripts\Activate.ps1
```

If PowerShell blocks activation, allow scripts for the current terminal session:

```powershell
Set-ExecutionPolicy -Scope Process -ExecutionPolicy Bypass
.\.venv\Scripts\Activate.ps1
```

### 3. Install dependencies

```powershell
python -m pip install --upgrade pip
python -m pip install -r requirements.txt
```

### 4. Apply database migrations

```powershell
python manage.py migrate
```

### 5. Create an administrator account

Create a new account interactively:

```powershell
python manage.py createsuperuser
```

Enter a username, email address, and a strong password when prompted.

### 6. Start the development server

```powershell



```

Keep the terminal open while using the application.

Open:

- Timetable: http://127.0.0.1:8000/
- Django Admin: http://127.0.0.1:8000/admin/

To stop the server, press `Ctrl+C` in the terminal.

## Optional Server Address

To allow access from another device on the same Wi-Fi network:

```powershell
python manage.py runserver 0.0.0.0:8000
```

Then open `http://YOUR-PC-IP-ADDRESS:8000/` on the other device.

To find the PC IP address:

```powershell
ipconfig
```

Look for the active Wi-Fi or Ethernet IPv4 address. Windows Firewall may ask you to allow Python to receive network connections.

## Test the Application

Run Django system checks:

```powershell
python manage.py check
```

Run the automated test suite:

```powershell
python manage.py test
```

## Create Deployment-Ready Configuration

Before deploying publicly, update `config/settings.py` to:

- Set `DEBUG = False`
- Add the deployment domain to `ALLOWED_HOSTS`
- Use an environment variable for `SECRET_KEY`
- Use a hosted PostgreSQL database instead of SQLite
- Configure static files with `collectstatic`

Do not expose the local development administrator password or SQLite database publicly.