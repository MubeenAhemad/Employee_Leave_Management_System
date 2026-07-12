# Employee Leave Management System

A full-stack web application built with **Django**, **Django REST Framework**, and **MySQL** that
digitizes a company's leave approval process — employees can apply for leave, and HR can review,
approve, or reject applications.

Built for: **The Kiran Academy – Python Full Stack Development Placement Readiness Assessment**

---

## Features

| Module | Description |
|---|---|
| 1. Employee Management | Add / View / Update / Delete employees |
| 2. Leave Management | Apply, view history, edit, delete leave applications |
| 3. Dashboard | Total employees, total applications, pending / approved / rejected counts |
| 4. Search | Search by employee name or employee ID |
| 5. Filters | Filter leaves by status and leave type; filter employees by department |
| 6. REST APIs | Full CRUD APIs for Employees and Leaves (DRF) |

**Bonus features implemented:** Login & Logout (session auth), Pagination, Bootstrap UI,
API Authentication (Session / Basic / Token via DRF), AJAX live search on the employee list.

---

## Tech Stack

- Python 3, Django 6
- Django REST Framework + django-filter
- MySQL (with SQLite fallback for local development)
- HTML5, CSS3, Bootstrap 5
- Git / GitHub

---

## Project Structure

```
leave_management_system/
├── config/                # Project settings, root urls, wsgi/asgi
├── accounts/               # Login/logout urls (uses Django's built-in auth views)
├── employees/               # Employee model, forms, views, admin, DRF serializers/API
│   └── management/commands/seed_data.py   # demo data seeder
├── leaves/                  # Leave model (FK -> Employee), forms, views, DRF serializers/API
├── templates/                # Bootstrap-based HTML templates (base, dashboard, employees, leaves)
├── static/css/style.css      # Custom styling
├── postman_collection.json   # Importable Postman collection for all APIs
├── requirements.txt
├── .env.example
└── manage.py
```

---

## Entity Relationship Diagram

```mermaid
erDiagram
    EMPLOYEE ||--o{ LEAVE : "applies for"

    EMPLOYEE {
        int id PK
        string employee_code UK
        string name
        string email UK
        string department
        string mobile_number
        date date_of_joining
    }

    LEAVE {
        int id PK
        int employee_id FK
        string leave_type
        date from_date
        date to_date
        text reason
        string status
        datetime applied_on
    }
```

One **Employee** can have many **Leave** applications (`ForeignKey` with `on_delete=CASCADE`).

---

## Setup Instructions

### 1. Clone and create a virtual environment

```bash
git clone <your-repo-url>
cd leave_management_system
python3 -m venv venv
source venv/bin/activate        # Windows: venv\Scripts\activate
pip install -r requirements.txt
```

### 2. Configure environment variables

```bash
cp .env.example .env
```

Edit `.env`:

- To run against **MySQL** (required by the assessment brief): set `USE_SQLITE=False` and fill in
  `DB_NAME`, `DB_USER`, `DB_PASSWORD`, `DB_HOST`, `DB_PORT`. First create the database:

  ```sql
  CREATE DATABASE leave_management_db CHARACTER SET utf8mb4;
  ```

- To run quickly with **SQLite** (handy for local testing without a MySQL server): set
  `USE_SQLITE=True`. The same Django models/migrations are used either way.

Load the `.env` file however you prefer (e.g. `python-dotenv`, `export $(cat .env | xargs)`, or
your shell/IDE's env support) before running Django commands, or just export the variables
directly:

```bash
export USE_SQLITE=True   # for a quick local run
```

### 3. Run migrations

```bash
python manage.py makemigrations
python manage.py migrate
```

### 4. Create an admin user

```bash
python manage.py createsuperuser
```

### 5. (Optional) Seed demo data

```bash
python manage.py seed_data
```

This creates 15 sample employees and ~25 sample leave applications so the dashboard, search,
and filters have data to show.

### 6. Run the development server

```bash
python manage.py runserver
```

Visit `http://127.0.0.1:8000/` — you'll be redirected to the login page, then to the dashboard.

---

## REST API Reference

All endpoints are under `/api/`. Browsable API auth available at `/api-auth/`.
Import `postman_collection.json` into Postman for ready-made requests.

### Employees

| Method | Endpoint | Description |
|---|---|---|
| GET | `/api/employees/` | List all employees (supports `?search=`, `?department=`, `?ordering=`) |
| POST | `/api/employees/` | Create a new employee |
| GET | `/api/employees/<id>/` | Retrieve one employee |
| PUT | `/api/employees/<id>/` | Full update |
| PATCH | `/api/employees/<id>/` | Partial update |
| DELETE | `/api/employees/<id>/` | Delete |

### Leaves

| Method | Endpoint | Description |
|---|---|---|
| GET | `/api/leaves/` | List all leaves (supports `?status=`, `?leave_type=`, `?search=`, `?ordering=`) |
| POST | `/api/leaves/` | Apply for leave |
| GET | `/api/leaves/<id>/` | Retrieve one leave application |
| PUT | `/api/leaves/<id>/` | Full update (e.g. HR approve/reject) |
| PATCH | `/api/leaves/<id>/` | Partial update |
| DELETE | `/api/leaves/<id>/` | Delete |

---

## Validation Rules

- All required fields must be filled (enforced by Django model/form fields).
- Email must be a valid, unique email address.
- Mobile number must be 10–15 digits (optionally prefixed with `+`), enforced with a
  `RegexValidator` on the model and re-checked in the DRF serializer.
- `from_date` must not be greater than `to_date` — enforced in the `Leave` model's `clean()`
  method (also called via `full_clean()` on save), in the Django `LeaveForm.clean()`, and again in
  the DRF `LeaveSerializer.validate()` so the rule holds for the web UI, the admin, and the API.

---

---

## Default Login (after seeding, if you created one via `createsuperuser`)

Use whatever username/password you set with `createsuperuser`. There is no hardcoded demo
account shipped in the repo for security reasons.

---

## Notes for the Viva

- Employee ↔ Leave is a classic one-to-many relationship via `ForeignKey(Employee, related_name='leaves')`.
- `Leave.number_of_days` is a computed `@property`, not stored, to avoid data duplication.
- The web UI (Django templates/views/forms) and the REST API (DRF serializers/generic views)
  are kept in separate, parallel code paths that both sit on top of the same models — so business
  rules like date validation are implemented at the model level first and mirrored in the form/serializer
  for good user-facing error messages.
- Pagination is implemented both for the web UI (Django `Paginator`, 10 per page) and the API
  (DRF `PageNumberPagination`, 10 per page).
