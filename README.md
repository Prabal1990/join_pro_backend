# Blog User/Post API (backend)

A small REST API built with Django + Django REST Framework. It manages two
resources — **Users** and **Posts** — where each user can author multiple
posts. There is no authentication: any client can create users and posts
directly. This is the backend/API-only service; the browsable UI lives in
the separate [`frontend`](../frontend) app, which talks to this API over
HTTP and is deployed independently.

## Stack

- Python 3.11, Django 5.2, Django REST Framework
- SQLite (default database)

## Project layout

```
config/         Django project (settings, root urls, wsgi/asgi)
blog/           App: models, serializers, DRF viewsets, admin, tests
requirements.txt
Makefile
postman_collection.json
.env.example
```

## Local setup

Requires Python 3.11+.

```bash
# 1. Clone and enter the repo
git clone <this-repo-url>
cd backend

# 2. Copy env file and adjust if needed
cp .env.example .env

# 3. Create venv + install dependencies
make install

# 4. Apply DB migrations (creates the User/Post tables in SQLite)
make migrate

# 5. Run the dev server
make run
```

The API is then available at http://127.0.0.1:8000/api/v1/.

Run the test suite with:

```bash
make test
```

## Configuration

All configuration is read from environment variables (see `.env.example`),
never hardcoded:

| Variable        | Purpose                                   | Default              |
|-----------------|--------------------------------------------|-----------------------|
| `DEBUG`         | Django debug mode                          | `True`               |
| `SECRET_KEY`    | Django secret key                          | insecure dev default |
| `ALLOWED_HOSTS` | Comma-separated allowed hosts              | `localhost,127.0.0.1` |
| `DATABASE_NAME` | SQLite file name (under project root)      | `db.sqlite3`         |
| `LOG_LEVEL`     | Root/app log level (DEBUG/INFO/WARNING...) | `INFO`               |
| `TIME_ZONE`     | Django time zone                           | `UTC`                |

## API

All API routes are versioned under `/api/v1/`.

| Method | Endpoint                | Description          |
|--------|--------------------------|-----------------------|
| GET    | `/healthcheck`           | Liveness probe        |
| GET    | `/api/v1/users/`         | List users            |
| POST   | `/api/v1/users/`         | Create a user         |
| GET    | `/api/v1/users/{id}/`    | Get a user by id      |
| PUT    | `/api/v1/users/{id}/`    | Update a user         |
| DELETE | `/api/v1/users/{id}/`    | Delete a user         |
| GET    | `/api/v1/posts/`         | List posts            |
| POST   | `/api/v1/posts/`         | Create a post         |
| GET    | `/api/v1/posts/{id}/`    | Get a post by id      |
| PUT    | `/api/v1/posts/{id}/`    | Update a post         |
| DELETE | `/api/v1/posts/{id}/`    | Delete a post         |

A Postman collection covering every endpoint above is included at
[`postman_collection.json`](postman_collection.json) — import it into
Postman and set the `base_url` variable (defaults to
`http://127.0.0.1:8000`).

## Logging

Structured console logging is configured in `config/settings.py`, with the
level controlled by `LOG_LEVEL`. Application code logs through the `blog`
logger, e.g. `INFO` on list/retrieve/create/update and `WARNING` on delete.

## Database migrations

Schema changes are managed through Django's built-in migration system:

```bash
make makemigrations   # generate new migrations after model changes
make migrate           # apply migrations
```
