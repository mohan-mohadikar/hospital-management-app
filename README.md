# Hospital-Management-APP

A modular Flask REST API for a healthcare system with role-based access (**Admin**, **Doctor**, **Member**).  
Supports user management, departments, doctor onboarding, appointments, availability, reimbursements, feature flags, and containerization via **Podman**.  
Built with **Postgres, SQLAlchemy, JWT, and Poetry**.

---

## 🚀 Features

### Authentication & Roles
- JWT authentication
- Roles: **Admin**, **Doctor**, **Member**

### User Management (Admin only)
- Create, update, delete, list users

### Department Management (Admin only)
- Create and list departments
- Assign doctors to departments

### Doctor Availability & Appointments
- Doctors set availability slots
- Members book appointments
- Prevents double-bookings
- Admin can view all appointments

### Reimbursement Management
- Members submit reimbursement claims
- Admin reviews and approves/rejects claims

### Feature Flags
- Toggle experimental features with environment variables

### Containerization
- Deployable with **Podman** (alternatively Docker)

---

## 🛠 Tech Stack

- **Backend:** Flask, Flask-JWT-Extended, SQLAlchemy, Marshmallow  
- **Database:** PostgreSQL  
- **Migrations:** Flask-Migrate (Alembic)  
- **Auth:** JWT  
- **Dependency Management:** Poetry  
- **Containerization:** Podman  

---

## 📂 Project Structure
```
src/
├── controllers/ # Flask blueprints (API routes)
├── repositories/ # DB queries
├── services/ # Business logic
├── models/ # SQLAlchemy models
├── schemas/ # Marshmallow schemas
├── utils/ # Helpers & decorators
├── extensions.py # db, jwt, migrate init
├── config.py # App configuration
└── logger.py # Logging setup

```
---

## ⚙️ Installation

### 1. Clone the repo
```bash
git clone https://github.com/your-org/healthcare-api.git
cd healthcare-api
```
### 2. Setup environment
```bash
cp .env.example .env
Update .env with your database URL, JWT secret, etc.
```
Example:
```bash
DATABASE_URL=postgresql://postgres:postgres@localhost:5432/healthcare
JWT_SECRET_KEY=super-secret-key
FEATURE_REIMBURSEMENT=True
FEATURE_APPOINTMENTS=True
```

### 3. Install dependencies with Poetry
```bash
poetry install
```

### 4. Setup database
```bash
poetry run flask db init
poetry run flask db migrate -m "init"
poetry run flask db upgrade
```

### 5. Run the app
```bash
poetry run python app.py
```