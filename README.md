# TaskFlow — To-do Task Manager

A lightweight task-management web application built with **Python, Flask, and SQLite**. Organize everyday work, set priorities and due dates, track completion, and quickly find tasks.

## Features
- Create, edit, complete, and delete tasks
- Set Low, Medium, or High priority
- Add optional due dates and descriptions
- Filter by All, Pending, and Completed
- Search task titles and descriptions
- Persistent SQLite database created automatically
- Responsive interface, input validation, and automated tests

## Tech stack
Python 3.10+ · Flask · SQLite · HTML · CSS · Jinja2 · pytest

## Quick start

### 1. Clone the repository
```bash
git clone https://github.com/YOUR_USERNAME/todo-task-app-python.git
cd todo-task-app-python
```

### 2. Create and activate a virtual environment

**Windows PowerShell**
```powershell
py -m venv .venv
.venv\\Scripts\\Activate.ps1
```

**macOS / Linux**
```bash
python3 -m venv .venv
source .venv/bin/activate
```

### 3. Install dependencies
```bash
python -m pip install --upgrade pip
pip install -r requirements.txt
```

### 4. Run the application
```bash
python run.py
```
Open http://127.0.0.1:5000. The SQLite database is created automatically in the `instance/` directory.

## Run tests
```bash
pytest -q
```

## Project structure
```text
todo-task-app-python/
├── app/
│   ├── __init__.py
│   ├── db.py
│   ├── routes.py
│   ├── templates/
│   │   ├── base.html
│   │   ├── index.html
│   │   └── edit.html
│   └── static/
│       └── style.css
├── tests/
│   └── test_tasks.py
├── .env.example
├── .gitignore
├── requirements.txt
├── run.py
└── README.md
```

## How to use
1. Add a task with a title, description, priority, and optional due date.
2. Mark tasks complete using the circular checkbox.
3. Edit task details or delete tasks.
4. Use status filters and search to find tasks.

## Configuration
For local development, the app uses SQLite and a development secret key. Set a strong `FLASK_SECRET_KEY` environment variable before deployment.

## Production notes
This is a single-user local starter application, not a hardened multi-user production service. Before public deployment, add authentication and authorization, CSRF protection, secure secret management, database migrations, rate limiting, and a production database. Do not expose Flask's development server to the public internet.

## Future improvements
- User accounts and personal task lists
- Recurring tasks and reminders
- Labels and categories
- REST API
- Docker and CI/CD deployment

