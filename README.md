# Employee Management System (EMS)

A simple, database-driven Employee Management System built with Python, Django, and MySQL.

## Features

- **Add Employee**: Create new employee records (First Name, Last Name, Position, Salary).
- **Display Employees**: View a list of all current employees in a clean table format.
- **Promote Employee**: Update an employee's position and salary.
- **Remove Employee**: Securely delete employee records from the database.

## Prerequisites

- Python 3.x
- Django 6.0.3+
- **MySQL Server** installed and running.
- **mysqlclient** (Python library for MySQL).

## Getting Started

### 1. MySQL Setup
Before running the project, you must set up the MySQL database. Open your MySQL terminal (or a tool like Workbench) and execute:

```sql
CREATE DATABASE ems_db;
CREATE USER 'ems_user'@'localhost' IDENTIFIED BY 'ems_password';
GRANT ALL PRIVILEGES ON ems_db.* TO 'ems_user'@'localhost';
FLUSH PRIVILEGES;
```

### 2. Activate Virtual Environment & Install Dependencies
Navigate to the project root and activate the virtual environment:

**For macOS/Linux:**
```bash
source venv/bin/activate
pip install mysqlclient
```

**For Windows:**
```bash
venv\Scripts\activate
pip install mysqlclient
```

*(Note: If `mysqlclient` fails to install due to missing system libraries, you can use `pip install pymysql` and add `import pymysql; pymysql.install_as_MySQLdb()` to your `settings.py`)*

### 3. Run Database Migrations
Apply the initial migrations to create the necessary tables in MySQL:
```bash
python manage.py migrate
```

### 4. Start the Development Server
Run the following command to start the server:
```bash
python manage.py runserver 8001
```

### 5. Access the Application
Open your web browser and go to:
[http://127.0.0.1:8001/](http://127.0.0.1:8001/)

## Project Structure
- `ems_project/`: Main Django project configuration.
- `employees/`: The core application handling employee logic and storage.
- `employees/templates/`: HTML templates with minimal, clean CSS.
