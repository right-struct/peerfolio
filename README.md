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
├── backend/            # FastAPI application (to be implemented)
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
- **Backend**: Python, FastAPI (to be implemented)
- **Database**: PostgreSQL (to be implemented)

## Team

- Nuramir - Database
- Dastan - Backend
- Madina - Frontend
- Bekaiym - Integration
# peerfolio
