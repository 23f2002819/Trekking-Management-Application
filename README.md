# 🏔️ TrailBlaze: Trekking Management Application

A role-based web application that manages the full lifecycle of a trek, from creation and approval to booking and completion.

**🔗 Live Demo:** https://trekking-management-application-5xxt.onrender.com

> Hosted on Render. The first load may take a little while if the service has been idle.

*Academic project: Modern Application Development I, IIT Madras BS Data Science (May 2026 term), later extended with production-oriented features.*

---

## ✨ Features

| Role | What they can do |
|---|---|
| **Admin** | View dashboard statistics, manage treks (create, update, delete), approve staff, search records, view all bookings |
| **Trek Staff** | Access the system after admin approval, view assigned treks, update profile |
| **Trekker** | Register, search and filter treks, book or cancel slots, view booking history, update profile |

## 🔄 Trek Workflow

```mermaid
flowchart LR
    A[Pending] --> B[Approved] --> C[Open] --> D[Completed]
```

## 🛠️ Tech Stack

| Layer | Technology |
|---|---|
| Backend | Python, Flask |
| Frontend | Jinja2, HTML, CSS, Bootstrap |
| Database | SQLite (academic version), PostgreSQL on Neon (deployed version) |
| Rate limiting | Redis (Upstash), Flask-Limiter |
| Testing and CI | pytest, GitHub Actions |
| Deployment | Docker, Render |

## 🏗️ Architecture

```mermaid
flowchart LR
    U[Browser] --> F[Flask app in Docker on Render]
    F --> P[(Neon PostgreSQL)]
    F --> R[(Upstash Redis)]
```

## ⚙️ Engineering Highlights

- **No overbooking:** booking and cancellation are atomic, and cancelled slots are restored.
- **Access control:** role-based authentication, with blacklisted users blocked from logging in.
- **Abuse protection:** rate limiting with Flask-Limiter and Redis.
- **Tested:** pytest suite with a concurrent booking test, run in CI against a PostgreSQL service.
- **Secure configuration:** secrets are kept in environment variables.

## 🚀 Run Locally

Requires Git and Docker.

```bash
git clone https://github.com/23f2002819/Trekking-Management-Application.git
cd Trekking-Management-Application
# create a .env file with your secrets
docker compose up --build
```


## 👤 Author

**Soumyodip Bhattacharya**
[GitHub](https://github.com/Soumyo321) · [LinkedIn](https://www.linkedin.com/in/soumyodip-bhattacharya/)
