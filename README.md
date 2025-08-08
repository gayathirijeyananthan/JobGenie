# JobGenie

A Django web application for job management and generation.

## Project Setup

This project uses Django 5.2.5 with Python 3.10.12 and SQLite as the database.

### Prerequisites

- Python 3.10 or higher
- pip (Python package installer)

### Installation

1. **Clone or navigate to the project directory:**
   ```bash
   cd /home/teamuki/Documents/BuildWithAi
   ```

2. **Create and activate the virtual environment:**
   ```bash
   # Create virtual environment
   python3 -m virtualenv jobgenie_env
   
   # Activate virtual environment
   source jobgenie_env/bin/activate
   ```

3. **Install dependencies:**
   ```bash
   pip install -r requirements.txt
   ```

4. **Run database migrations:**
   ```bash
   python manage.py migrate
   ```

5. **Create a superuser (optional):**
   ```bash
   python manage.py createsuperuser
   ```

6. **Start the development server:**
   ```bash
   python manage.py runserver
   ```

7. **Access the application:**
   - Main site: http://127.0.0.1:8000/
   - Admin panel: http://127.0.0.1:8000/admin/

### Project Structure

```
JobGenie/
├── JobGenie/              # Django project settings
│   ├── __init__.py
│   ├── settings.py        # Project settings
│   ├── urls.py           # Main URL configuration
│   ├── wsgi.py           # WSGI configuration
│   └── asgi.py           # ASGI configuration
├── jobgenie_env/         # Virtual environment
├── manage.py             # Django management script
├── requirements.txt      # Python dependencies
├── db.sqlite3           # SQLite database (created after migration)
└── README.md            # This file
```

### Dependencies

- Django 5.2.5
- asgiref 3.9.1
- sqlparse 0.5.3
- typing_extensions 4.14.1

### Database

This project uses SQLite as the default database, which is perfect for development and small to medium-sized applications. The database file (`db.sqlite3`) will be created automatically when you run the first migration.

### Development

To start developing:

1. Activate the virtual environment: `source jobgenie_env/bin/activate`
2. Make your changes to the code
3. Run migrations if you modify models: `python manage.py makemigrations && python manage.py migrate`
4. Start the server: `python manage.py runserver`

### Virtual Environment

The virtual environment (`jobgenie_env`) contains all the project dependencies isolated from your system Python installation. Always activate it before working on the project:

```bash
source jobgenie_env/bin/activate
```

To deactivate the virtual environment:
```bash
deactivate
```

### Adding New Dependencies

If you need to add new packages:

1. Activate the virtual environment
2. Install the package: `pip install package_name`
3. Update requirements.txt: `pip freeze > requirements.txt`

### Troubleshooting

- If you get permission errors, make sure you're using the virtual environment
- If migrations fail, try deleting `db.sqlite3` and running `python manage.py migrate` again
- Make sure you're in the correct directory when running Django commands
