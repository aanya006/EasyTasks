# EasyTasks

A full-stack task management system for organizations to manage employees, clients, and task assignments. Deployed at [easytasks.in](https://easytasks.in).

## Features

**Manager Dashboard**
- Create and manage employee accounts
- Add and manage clients
- Assign tasks to employees with deadlines and progress tracking
- View all tasks with filtering by date and status

**Employee Dashboard**
- View assigned tasks
- Update task progress and status

**Authentication**
- JWT-based authentication with role-based access control
- Separate views and permissions for Managers and Employees
- Passwords hashed with bcrypt

## Tech Stack

| Layer     | Technology                                              |
|-----------|---------------------------------------------------------|
| Frontend  | React 18, React Router, Bootstrap 5, React-Bootstrap   |
| Backend   | Flask, SQLAlchemy, Marshmallow, Flask-JWT-Extended      |
| Database  | PostgreSQL                                              |

## Project Structure

```
EasyTasks/
├── frontend/          # React application
│   ├── src/
│   │   ├── App.js             # Routing and auth wrapper
│   │   ├── Login.js           # Authentication
│   │   ├── modules/
│   │   │   ├── client/        # Client CRUD
│   │   │   ├── employee/      # Employee CRUD
│   │   │   └── task/          # Task management
│   │   └── ...
│   └── package.json
├── backend/           # Flask API
│   ├── app/
│   │   ├── __init__.py        # App factory, blueprint registration
│   │   ├── client/            # Client endpoints & model
│   │   ├── employee/          # Employee endpoints, login & model
│   │   └── tasks/             # Task endpoints & model
│   ├── config.py
│   ├── requirements.txt
│   └── db/                    # Database schema & seed data
└── README.md
```

## Getting Started

### Prerequisites
- Node.js (v16+)
- Python 3.9+
- PostgreSQL

### Database Setup

1. Start PostgreSQL and create a database
2. Load the schema and seed data:
   ```bash
   psql -U postgres -f backend/db/postgres-tasks-schema.dump
   psql -U postgres -f backend/db/postgres-tasks-data.dump
   ```

### Backend

```bash
cd backend
python -m venv venv
source venv/bin/activate
pip install -r requirements.txt
cp .env.example .env   # then edit with your database credentials
flask run --host localhost --port 9876
```

### Frontend

```bash
cd frontend
npm install
cp .env.example .env   # then edit API URL if needed
npm start
```

The app will be running at `http://localhost:3000`.

## API Endpoints

| Method | Endpoint                 | Description            | Auth     |
|--------|--------------------------|------------------------|----------|
| POST   | `/employee/login`        | Authenticate user      | No       |
| GET    | `/employee/list`         | List all employees     | Manager  |
| POST   | `/employee/create`       | Create employee        | Manager  |
| PUT    | `/employee/update`       | Update employee        | Manager  |
| DELETE | `/employee/delete`       | Delete employee        | Manager  |
| GET    | `/client/list`           | List all clients       | Manager  |
| POST   | `/client/create`         | Create client          | Manager  |
| PUT    | `/client/update`         | Update client          | Manager  |
| DELETE | `/client/delete`         | Delete client          | Manager  |
| GET    | `/tasks/list`            | List all tasks         | Both     |
| POST   | `/tasks/create`          | Create task            | Manager  |
| PUT    | `/tasks/update`          | Update task            | Both     |
| DELETE | `/tasks/delete`          | Delete task            | Manager  |
