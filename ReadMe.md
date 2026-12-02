
# EmpTrack — Employee Management System

![Python](https://img.shields.io/badge/Python-3776AB?style=for-the-badge&logo=python&logoColor=white)
![Flask](https://img.shields.io/badge/Flask-000000?style=for-the-badge&logo=flask&logoColor=white)
![SQLite](https://img.shields.io/badge/SQLite-003B57?style=for-the-badge&logo=sqlite&logoColor=white)
![SQLAlchemy](https://img.shields.io/badge/SQLAlchemy-D71F00?style=for-the-badge&logo=sqlalchemy&logoColor=white)
![HTML5](https://img.shields.io/badge/HTML5-E34F26?style=for-the-badge&logo=html5&logoColor=white)
![CSS3](https://img.shields.io/badge/CSS3-1572B6?style=for-the-badge&logo=css&logoColor=white)
![Jinja2](https://img.shields.io/badge/Jinja2-B41717?style=for-the-badge&logo=jinja&logoColor=white)

## Overview

EmpTrack is a Flask-based Employee Management System designed to simplify the management of employee records through a web-based interface.

The application supports complete CRUD (Create, Read, Update, Delete) operations and uses SQLite for persistent data storage, with SQLAlchemy ORM for database management.

This project demonstrates the practical implementation of backend development, database integration, dynamic template rendering, and frontend development using Python and Flask.

## Features

- Add new employee records.
- View all employees in a structured table.
- Edit existing employee information.
- Automatically populate existing employee details in update forms.
- Delete employee records.
- Persistent data storage using SQLite.
- Automatic database table initialization.
- HTML form validation.
- Database-level constraints.
- Dynamic HTML rendering using Jinja2.
- Simple and consistent web interface.

## Technology Stack

| Technology | Purpose |
|------------|---------|
| Python | Core programming language |
| Flask | Backend web framework |
| SQLite | Relational database |
| SQLAlchemy | Object Relational Mapping (ORM) |
| Flask-SQLAlchemy | Flask and database integration |
| HTML5 | Frontend structure |
| CSS3 | User interface styling |
| Jinja2 | Dynamic template rendering |
| Git & GitHub | Version control |

## Project Structure

```text
EmpTrack/
│
├── app.py
├── model.py
├── requirements.txt
├── README.md
├── .gitignore
│
├── templates/
│   ├── home.html
│   ├── add_employee.html
│   └── edit_employee.html
│
├── static/
│   ├── css/
│   └── images/
│
└── instance/
    └── my.sqlite3
```

The `instance/` directory contains the local SQLite database and is excluded from version control.

## Database Schema

The application uses an Employee model to store employee information.

| Field | Data Type | Constraints |
|-------|-----------|-------------|
| id | Integer | Primary Key |
| name | String | Not Null |
| salary | Float | Greater than 0, Nullable |
| age | Integer | Greater than 0, Nullable |

Database operations are handled through SQLAlchemy ORM.

## Application Routes

| Route | HTTP Method | Description |
|-------|-------------|-------------|
| `/` | GET | Display all employee records |
| `/add_employee` | GET | Display employee creation form |
| `/add_employee` | POST | Create a new employee |
| `/edit_employee/<id>` | GET | Display existing employee details |
| `/edit_employee/<id>` | POST | Update employee information |
| `/delete_employee/<id>` | GET | Delete an employee record |

## Application Architecture

```text
          User / Browser
                 │
                 ▼
       HTML & CSS Interface
                 │
                 ▼
          Flask Backend
                 │
                 ▼
         SQLAlchemy ORM
                 │
                 ▼
          SQLite Database
```

## Installation and Setup

### 1. Clone the repository

```bash
git clone https://github.com/umar-sayyed/EmpTrack.git
```

### 2. Navigate to the project directory

```bash
cd EmpTrack
```

### 3. Create a virtual environment

```bash
python -m venv .venv
```

### 4. Activate the virtual environment

Linux / macOS:

```bash
source .venv/bin/activate
```

Windows (PowerShell):

```powershell
.venv\Scripts\Activate.ps1
```

### 5. Install dependencies

```bash
pip install -r requirements.txt
```

### 6. Run the application

```bash
python app.py
```

### 7. Open the application

Visit the following URL in your browser:

http://127.0.0.1:5000

The SQLite database and required tables will be initialized automatically when the application starts.

## CRUD Operations

| Operation | Functionality |
|-----------|---------------|
| Create | Register new employees |
| Read | Retrieve and display employee records |
| Update | Modify existing employee information |
| Delete | Remove employee records |

## Learning Outcomes

Through the development of this project, I gained practical experience in:

- Flask application development.
- HTTP GET and POST methods.
- CRUD operations.
- Relational database management.
- SQLAlchemy ORM and database sessions.
- Database models and constraints.
- Jinja2 template rendering.
- HTML form handling.
- Frontend and backend integration.
- Git and GitHub version control.

## Future Improvements

- Employee search and filtering.
- Pagination and sorting.
- User authentication and authorization.
- Employee department and designation fields.
- Improved server-side input validation.
- Secure POST-based deletion with CSRF protection.
- Error handling and flash messages.
- Employee analytics dashboard.
- CSV and Excel export functionality.
- PostgreSQL database integration.
- Cloud deployment.

## Project Status

Core CRUD functionality implemented.

This project is developed for educational purposes and is intended for local development. Additional security, validation and deployment configurations are required before production use.

## Author

Developed by Umar Sayyed.

GitHub: [umar-sayyed](https://github.com/umar-sayyed)

---

If you find this project useful, consider giving the repository a star.
