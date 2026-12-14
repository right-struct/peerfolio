# Peerfolio

Student Portfolio Feedback Platform - a web application where students publish links to their projects and receive feedback from peers.

## Project Structure

```
peerfolio/
├── frontend/           # HTML, CSS, JS files
│   ├── assets/        # Images, fonts
│   ├── css/           # Stylesheets
│   ├── js/            # JavaScript modules
│   └── *.html         # Pages
├── backend/            # FastAPI application and PostgreSQL database layer
├── docs/               # Documentation
└── README.md
```

## Pages

| Page | Description |
|------|-------------|
| `index.html` | Explore projects with search and filter |
| `login.html` | User login |
| `register.html` | User registration |
| `my-projects.html` | User's own projects (CRUD) |
| `project-form.html` | Create/edit project |
| `project.html` | Project details and feedback |

## Frontend Setup

To preview the frontend locally:

```bash
cd frontend
python3 -m http.server 8080
```

Then open http://localhost:8080 in your browser.

### Mock Data

The `index.html` page uses mock data for preview. To switch to real API:

1. Open `frontend/index.html`
2. Change `USE_MOCK_DATA = true` to `USE_MOCK_DATA = false`

## Tech Stack

- **Frontend**: HTML, CSS, Vanilla JavaScript
- **Backend**: Python, FastAPI, SQLAlchemy 2.x
- **Database**: PostgreSQL
- **Migrations**: Alembic

## Backend & Database Setup

Create a virtual environment from the repository root and install the backend dependencies:

```bash
python3 -m venv .venv
source .venv/bin/activate
pip install -r backend/requirements.txt
```

The requirements include FastAPI, Uvicorn, SQLAlchemy 2.x, Alembic, `psycopg[binary]` (psycopg 3), and `python-dotenv`.

Copy `.env.example` to `.env` in the repository root and set `DATABASE_URL` to your PostgreSQL connection URL. Do not commit `.env` or put credentials in source control. `backend/app/database.py` loads the root `.env`; when `python-dotenv` is unavailable, it uses a standard-library fallback parser. It normalizes `postgres://`, `postgresql://`, and `postgresql+psycopg2://` URLs to `postgresql+psycopg://` for the configured driver.

## Database Migrations (Alembic)

Run Alembic commands from `backend/` with the virtual environment active and `DATABASE_URL` configured:

```bash
cd backend
alembic current
alembic heads
alembic upgrade head
alembic downgrade -1
```

Apply `alembic upgrade head` once to each database instance that needs the schema. `alembic downgrade -1` reverts one migration and can remove the initial schema. When models change, create a migration and review it before applying:

```bash
alembic revision --autogenerate -m "describe the schema change"
```

Run `pytest` against a separate test database or database branch. Do not point destructive test setup at a database containing demo data.

## Database Schema Overview

The initial migration creates three tables. All primary keys are integer IDs; timestamps use timezone-aware `TIMESTAMPTZ` and default to `now()`.

| Table | Columns and constraints |
|---|---|
| `users` | `id` INTEGER primary key; `name` VARCHAR(100) NOT NULL; `email` VARCHAR(254) NOT NULL and unique (`uq_users_email`); `password_hash` TEXT NOT NULL; `created_at` TIMESTAMPTZ NOT NULL DEFAULT `now()`. |
| `projects` | `id` INTEGER primary key; `owner_id` INTEGER NOT NULL references `users.id` with `ON DELETE RESTRICT`; `title` VARCHAR(120) NOT NULL; `description` TEXT NOT NULL; `project_url` TEXT NOT NULL; `category` VARCHAR(50) NOT NULL; `created_at` and `updated_at` TIMESTAMPTZ NOT NULL DEFAULT `now()`. Checks enforce trimmed title length 3–120 (`ck_projects_title_len`), trimmed description length 10–2000 (`ck_projects_desc_len`), URL length at most 2048 and an HTTP(S) scheme (`ck_projects_url_scheme_len`), and an allowed category (`ck_projects_category_allowed`). |
| `feedback` | `id` INTEGER primary key; `project_id` INTEGER NOT NULL references `projects.id` with `ON DELETE CASCADE`; `author_id` INTEGER NOT NULL references `users.id` with `ON DELETE RESTRICT`; `content` TEXT NOT NULL; `is_addressed` BOOLEAN NOT NULL DEFAULT `false`; `created_at` and `updated_at` TIMESTAMPTZ NOT NULL DEFAULT `now()`. Check `ck_feedback_content_len` enforces trimmed content length 1–1000. |

Relationships are `users` 1:N `projects`, `users` 1:N `feedback`, and `projects` 1:N `feedback`. The indexed foreign keys are `ix_projects_owner_id`, `ix_feedback_project_id`, and `ix_feedback_author_id`; deleting a project cascades to its feedback rows.

Project categories are `web`, `mobile`, `ai-ml`, `systems`, `design`, and `other`. `author_name` is obtained by joining feedback to `users`, and `feedback_count` is computed with an aggregate query rather than stored in a column. Email normalization and the one-way `is_addressed` transition are service-layer rules.

## Team

- Nuramir - Database
- Dastan - Backend
- Madina - Frontend
- Bekaiym - Integration
# peerfolio
