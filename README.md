# Mawidi (موعدي)

Full-stack medical appointment booking SaaS built for Algeria — connecting patients with verified doctors across all **69 wilayas** and **26 medical specialties**, with full **French / English / Arabic (RTL)** support.

**Live App:** [https://mawidi-1.vercel.app](https://mawidi-1.vercel.app)

---

## Screenshots

### Desktop (PC)

| Landing Page & Doctor Search | Doctor Registration |
| :---: | :---: |
| ![Mawidi Desktop Home](docs/screenshots/desktop-home.png) | ![Mawidi Desktop Doctor Registration](docs/screenshots/desktop-register.png) |

### Mobile (Phone)

<table>
  <tr>
    <th align="center">Landing Page (Mobile)</th>
    <th align="center">Doctor / Patient Login (Mobile)</th>
  </tr>
  <tr>
    <td align="center">
      <img src="docs/screenshots/mobile-home.png" alt="Mawidi Mobile Home" width="270" />
    </td>
    <td align="center">
      <img src="docs/screenshots/mobile-login.png" alt="Mawidi Mobile Login" width="270" />
    </td>
  </tr>
</table>

---

## Core Features

- **Doctor Discovery & Instant Booking:** Search verified doctors by name, medical specialty (26 specialties), Algerian wilaya (69 wilayas), and gender, with instant guest or registered-patient booking.
- **Dual Booking Modes:** Supports both **time-slot scheduling** (configurable consultation duration, working hours, and emergency blocked slots) and **queue-based daily ticketing** (with daily capacity caps and cutoff times).
- **Trilingual & RTL-Ready:** Seamless switching between **French**, **English**, and **Arabic** (`dir="rtl"`) across the landing page, booking flow, and dashboards.
- **Role-Based Dashboards:**
  - **Doctors:** Agenda calendar, appointment confirmation/cancellation/rescheduling, manual walk-in booking, assistant management, analytics & no-show tracking, custom public profile URL (`/:slug`), and billing.
  - **Assistants / Secretaries:** Scoped clinic dashboard access for managing daily bookings and schedules.
  - **Patients:** Personal appointment history, rescheduling, and single-use opaque cancellation token links for guest bookings.
  - **Admins:** Platform metrics and doctor verification approval workflow.
- **Notifications & Payments:** Async SMTP email notifications (`aiosmtplib`), Sobersys SMS notifications, Cloudinary profile photo uploads, and Chargily Pay subscription checkout & webhooks.
- **Security Hardening:** HTTP-only JWT cookie authentication with refresh rotation, CSRF origin/token protection, SlowAPI rate limiting, and strict Pydantic v2 validation.

---

## Tech Stack

| Layer | Technology |
| :--- | :--- |
| **Frontend** | React 18, TypeScript, Vite, Tailwind CSS, Zustand, React Router v6, i18next, Axios |
| **Backend** | Python 3.11+, FastAPI (async), SlowAPI, Pydantic v2 |
| **Database & ORM** | PostgreSQL (`asyncpg`), SQLAlchemy 2.0 (async), Alembic |
| **Auth & Security** | JWT (`python-jose`), bcrypt (`passlib`), HTTP-only cookies + CSRF middleware |
| **Integrations** | Chargily Pay (billing), Cloudinary (media), Sobersys (SMS), `aiosmtplib` (email) |
| **Deployment** | Vercel (Frontend), Render (Backend), Neon / PostgreSQL, Docker Compose (local DB) |

---

## Project Structure

```text
mawidi/
├── apps/
│   ├── backend/
│   │   ├── alembic/              # Database migrations
│   │   ├── app/
│   │   │   ├── api/v1/routers/   # Auth, search, doctors, appointments, dashboard, admin, billing, webhooks
│   │   │   ├── core/             # Config, security, JWT/CSRF dependencies, rate limiter
│   │   │   ├── db/               # Async SQLAlchemy engine & session
│   │   │   ├── models/           # ORM models (Doctor, Patient, Appointment, Assistant, WorkingHours, ...)
│   │   │   ├── schemas/          # Pydantic v2 request/response schemas & Algerian wilaya/specialty enums
│   │   │   └── services/         # Appointment, auth, email, SMS, storage, and payment services
│   │   ├── requirements.txt
│   │   └── .env.example
│   └── frontend/
│       ├── src/
│       │   ├── components/       # Landing, dashboard widgets, admin, shared UI
│       │   ├── constants/        # Fallback Algerian wilayas & medical specialties
│       │   ├── i18n/locales/     # French, English, and Arabic translations
│       │   ├── lib/              # Axios API client & Zustand auth store
│       │   └── pages/            # Public, patient, doctor dashboard, and admin pages
│       ├── .env.production
│       └── vercel.json
├── docs/
│   └── screenshots/              # Desktop & mobile UI screenshots
└── docker-compose.yml            # Local PostgreSQL 16 service
```

---

## Getting Started

### Prerequisites

- **Python** 3.11+
- **Node.js** 20+
- **PostgreSQL** 15+ (or **Docker** with Docker Compose)

### 1. Start Local Database

```bash
docker compose up -d postgres
```

### 2. Backend Setup

```bash
cd apps/backend
python -m venv venv

# Activate virtual environment
source venv/bin/activate        # Linux / macOS
# venv\Scripts\activate         # Windows

pip install -r requirements.txt

# Configure environment variables
cp .env.example .env            # Linux / macOS (use `copy .env.example .env` on Windows)

# Run database migrations
alembic upgrade head

# Start FastAPI dev server
uvicorn app.main:app --reload --port 8000
```

### 3. Frontend Setup

```bash
cd apps/frontend
npm install
npm run dev
```

The frontend runs at `http://localhost:5173` and proxies/connects to the FastAPI backend at `http://localhost:8000/api/v1`.

---

## Key Environment Variables

| Variable | Scope | Description |
| :--- | :--- | :--- |
| `DATABASE_URL` | Backend | Async PostgreSQL URI (`postgresql+asyncpg://...`) |
| `SECRET_KEY` | Backend | Strong random key for signing JWT access/refresh tokens |
| `CORS_ORIGINS` | Backend | JSON list of allowed frontend origins (e.g. `["https://mawidi-1.vercel.app"]`) |
| `FRONTEND_URL` | Backend | Public frontend base URL used in email & SMS links |
| `SMTP_HOST`, `SMTP_PORT`, `SMTP_USER`, `SMTP_PASSWORD`, `SMTP_FROM` | Backend | SMTP credentials for async email notifications (falls back to console mock in dev) |
| `CLOUDINARY_*` | Backend | Optional Cloudinary credentials for doctor profile photos |
| `CHARGILY_*` | Backend | Chargily Pay API key & webhook secret for doctor subscriptions |
| `VITE_API_URL` | Frontend | Backend API base URL (e.g. `https://mawidi.onrender.com/api/v1`) |

---

## API Documentation

With the backend running locally, interactive API docs are available at:

- **Swagger UI:** `http://localhost:8000/docs`
- **ReDoc:** `http://localhost:8000/redoc`
- **Health Check:** `http://localhost:8000/health`

---

## Deployment

- **Frontend (Vercel):** Set root directory to `apps/frontend`, build command `npm run build`, output directory `dist`, and `VITE_API_URL` pointing to your backend `/api/v1`.
- **Backend (Render / Docker):** Deploy `apps/backend`, run `alembic upgrade head`, and start with `uvicorn app.main:app --host 0.0.0.0 --port $PORT`.

---

## License

All rights reserved.
