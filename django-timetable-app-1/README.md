# Django Timetable Application

This is a Django web application that allows students to view their class timetable. The application displays a weekly class timetable from Monday to Friday, showing the course code, course title, lecture venue, day, and time for each class. 

## Features

- **View Timetable**: Students can view their weekly class timetable.
- **CRUD Operations**: Administrators can create, read, update, and delete timetable entries.
- **Conflict Prevention**: The application prevents scheduling conflicts where two classes are assigned to the same venue at the same time.
- **Filtering Options**: Users can filter the timetable by department or level.

## Project Structure

```
django-timetable-app
├── manage.py
├── requirements.txt
├── README.md
├── config
│   ├── __init__.py
│   ├── settings.py
│   ├── urls.py
│   ├── asgi.py
│   └── wsgi.py
├── timetable
│   ├── migrations
│   │   └── __init__.py
│   ├── templates
│   │   └── timetable
│   │       ├── timetable_list.html
│   │       └── timetable_form.html
│   ├── __init__.py
│   ├── admin.py
│   ├── apps.py
│   ├── forms.py
│   ├── models.py
│   ├── urls.py
│   └── views.py
└── tests
    ├── __init__.py
    └── test_timetable.py
```

## Setup Instructions

1. **Install Python**: Ensure that Python is installed on your system. You can download it from [python.org](https://www.python.org/downloads/).

2. **Install Django**: Install Django and other dependencies listed in `requirements.txt` by running:
   ```
   pip install -r requirements.txt
   ```

3. **Run Migrations**: Apply database migrations by running:
   ```
   python manage.py migrate
   ```

4. **Run the Development Server**: Start the development server with:
   ```
   python manage.py runserver
   ```

5. **Access the Application**: Open your web browser and go to `http://127.0.0.1:8000/` to access the application.

## Usage

- Students can view their timetable by navigating to the timetable section of the application.
- Administrators can log in to the admin interface to manage timetable entries.

## License

This project is licensed under the MIT License. See the LICENSE file for more details.