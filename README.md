# CI/CD Pipeline

A demonstration of a fully automated CI/CD pipeline built with **GitHub Actions**, deploying a Python **Flask** REST API to **Render**.

## Overview

This project showcases:
- A RESTful task management API built with Flask
- Automated testing and linting on every push and pull request
- Automatic deployment to Render on every merge to `main`

## Tech Stack

- **Python** / **Flask** — REST API
- **pytest** — testing
- **flake8** — linting
- **GitHub Actions** — CI/CD workflows
- **Render** — cloud deployment
- **gunicorn** — production WSGI server

## API Endpoints

| Method | Endpoint | Description |
|--------|----------|-------------|
| GET | `/` | Health check |
| GET | `/tasks` | List all tasks |
| POST | `/tasks` | Create a task |
| GET | `/tasks/<id>` | Get a task |
| PATCH | `/tasks/<id>` | Update a task |
| DELETE | `/tasks/<id>` | Delete a task |

### Example

```bash
# Create a task
curl -X POST https://<your-render-url>/tasks \
  -H "Content-Type: application/json" \
  -d '{"title": "Buy milk"}'

# List all tasks
curl https://<your-render-url>/tasks
```

## CI/CD Workflows

### CI — `.github/workflows/ci.yml`
Runs on every push and pull request:
1. Installs dependencies
2. Lints with flake8
3. Runs the pytest test suite

### CD — `.github/workflows/cd.yml`
Runs on every merge to `main`:
1. Triggers a Render deploy hook to deploy the latest version

## Local Setup

```bash
git clone https://github.com/rches13/CI-CD-Pipeline.git
cd CI-CD-Pipeline

python3 -m venv .venv
source .venv/bin/activate

pip install -r requirements-dev.txt

# Run tests
pytest tests/ -v

# Start the dev server
flask --app wsgi:app run
```

## Project Structure

```
├── app/
│   ├── __init__.py       # App factory
│   └── routes.py         # API endpoints
├── tests/
│   └── test_routes.py    # pytest test suite
├── .github/
│   └── workflows/
│       ├── ci.yml        # CI workflow
│       └── cd.yml        # CD workflow
├── render.yaml           # Render deployment config
├── wsgi.py               # WSGI entry point
├── requirements.txt      # Production dependencies
└── requirements-dev.txt  # Dev/test dependencies
```
