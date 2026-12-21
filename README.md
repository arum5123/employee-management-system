# Employee Management System (EMS)

A professional Employee Management System built using Python, Flask and Bootstrap, with a DevOps-focused deployment architecture.

## Project Overview

The Employee Management System (EMS) is designed to manage employee-related operations through a centralized web application.

The project follows a Modular Monolith architecture and is being developed with scalability, maintainability and automated deployment in mind.

## Current Status

- [x] Flask application setup
- [x] Bootstrap dashboard UI
- [x] Python virtual environment
- [x] Git version control
- [x] GitHub repository setup
- [ ] PostgreSQL database integration
- [ ] User authentication and authorization
- [ ] Employee management
- [ ] Department management
- [ ] Attendance management
- [ ] Leave management
- [ ] Reports and dashboard integration
- [ ] Docker deployment
- [ ] CI/CD with GitHub Actions
- [ ] Monitoring with Prometheus and Grafana

## Planned Features

- User authentication and role-based access
- Employee CRUD operations
- Department management
- Attendance tracking
- Leave request and approval workflow
- Dashboard and reports
- Audit logging

## Technology Stack

| Component | Technology |
|---|---|
| Backend | Python, Flask |
| Frontend | HTML, CSS, Bootstrap |
| Database | PostgreSQL |
| ORM | SQLAlchemy |
| Database Migrations | Flask-Migrate |
| Authentication | Flask-Login |
| Form Security | Flask-WTF |
| Application Server | Gunicorn |
| Web Server | Nginx |
| Containerization | Docker |
| Orchestration | Docker Compose |
| CI/CD | GitHub Actions |
| Monitoring | Prometheus, Grafana, Loki |
| Version Control | Git, GitHub |

## Project Architecture

The application follows a Modular Monolith architecture.

```text
employee-management-system/
├── app/
│   ├── attendance/
│   ├── auth/
│   ├── departments/
│   ├── employees/
│   ├── leave/
│   ├── models/
│   ├── reports/
│   ├── static/
│   │   ├── css/
│   │   ├── images/
│   │   └── js/
│   └── templates/
├── docs/
├── migrations/
├── nginx/
├── scripts/
├── tests/
├── .gitignore
└── requirements.txt
```

## Installation and Setup

### 1. Clone the repository

```bash
git clone https://github.com/arum5123/employee-management-system.git
cd employee-management-system
```

### 2. Create a virtual environment

```bash
python3 -m venv .venv
```

### 3. Activate the virtual environment

```bash
source .venv/bin/activate
```

### 4. Install dependencies

```bash
pip install -r requirements.txt
```

### 5. Run the application

```bash
python -c "from app import create_app; create_app().run(host='0.0.0.0', port=5000, debug=True)"
```

Open the application at:

`http://localhost:5000`

## Development Roadmap

The project will be developed in phases:

1. Application foundation and dashboard
2. PostgreSQL database integration
3. Authentication and role management
4. Employee and department modules
5. Attendance and leave management
6. Testing and application security
7. Docker and Nginx deployment
8. GitHub Actions CI/CD pipeline
9. Monitoring and logging

## Repository

GitHub: https://github.com/arum5123/employee-management-system

---

**Project:** Employee Management System  
**Backend:** Python Flask  
**Architecture:** Modular Monolith  
**Deployment Target:** Ubuntu Server
