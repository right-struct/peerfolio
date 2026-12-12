# API Documentation

## Base URL

```
/api
```

## Authentication

All endpoints except registration and login require JWT token:

```
Authorization: Bearer <token>
```

## Endpoints

### Auth

| Method | Endpoint | Description | Status |
|--------|----------|-------------|--------|
| POST | `/auth/register` | Create user | 201 |
| POST | `/auth/login` | Get JWT token | 200 |
| GET | `/auth/me` | Current user | 200 |

### Projects

| Method | Endpoint | Description | Status |
|--------|----------|-------------|--------|
| GET | `/projects` | List all projects | 200 |
| GET | `/projects/my` | User's projects | 200 |
| GET | `/projects/{id}` | Project details | 200 |
| POST | `/projects` | Create project | 201 |
| PATCH | `/projects/{id}` | Update own project | 200 |
| DELETE | `/projects/{id}` | Delete own project | 204 |

### Feedback

| Method | Endpoint | Description | Status |
|--------|----------|-------------|--------|
| GET | `/projects/{id}/feedback` | List feedback | 200 |
| POST | `/projects/{id}/feedback` | Add feedback | 201 |
| PATCH | `/feedback/{id}` | Update own feedback | 200 |
| DELETE | `/feedback/{id}` | Delete own feedback | 204 |
| PATCH | `/feedback/{id}/addressed` | Mark as addressed (owner only) | 200 |

## Error Codes

| Code | Description |
|------|-------------|
| 401 | Missing/invalid JWT |
| 403 | Insufficient permissions |
| 404 | Not found |
| 409 | Email already exists |
| 422 | Invalid input |

## Request/Response Formats

### Register
```json
// POST /auth/register
// Request
{ "name": "string", "email": "string", "password": "string" }

// Response (201)
{ "id": 1, "name": "string", "email": "string" }
```

### Login
```json
// POST /auth/login
// Request
{ "email": "string", "password": "string" }

// Response (200)
{ "access_token": "string", "token_type": "bearer" }
```

### Project
```json
// Request (create/update)
{ "title": "string", "description": "string", "project_url": "string", "category": "string" }

// Response
{ "id": 1, "owner_id": 1, "author_name": "string", "title": "string", "description": "string", "project_url": "string", "category": "string", "feedback_count": 0, "created_at": "datetime", "updated_at": "datetime" }
```

### Feedback
```json
// Request (create/update)
{ "content": "string" }

// Response
{ "id": 1, "project_id": 1, "author_id": 1, "author_name": "string", "content": "string", "is_addressed": false, "created_at": "datetime", "updated_at": "datetime" }
```
