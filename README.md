# Django Starter Kit

A minimal, production-ready Django starter with split settings, WhiteNoise static files, and Render.com deployment.

## Project Structure

```
├── apps/
│   └── core/              # Default app with home page & health check
├── config/
│   ├── settings/
│   │   ├── base.py        # Shared settings
│   │   ├── development.py # SQLite, DEBUG=True
│   │   └── production.py  # Postgres, security hardened
│   ├── urls.py
│   └── wsgi.py
├── templates/             # Project-level templates
├── static/                # Project-level static files
├── .github/workflows/     # GitHub Actions CI
├── render.yaml            # Render.com blueprint
├── build.sh               # Render build script
└── manage.py
```

## Quick Start

```bash
# Clone and enter the project
git clone <your-repo-url> && cd django-starter-kit

# Create virtual environment
python -m venv venv && source venv/bin/activate

# Install dependencies
pip install -r requirements-dev.txt

# Run migrations
python manage.py migrate

# Create superuser
python manage.py createsuperuser

# Start dev server
python manage.py runserver
```

## Running Tests

```bash
python manage.py test
```

## Linting

```bash
ruff check .
ruff format .
```

## Deploy to Render

1. Push this repo to GitHub
2. Go to [Render Dashboard](https://dashboard.render.com)
3. Click **New** → **Blueprint**
4. Connect your GitHub repo
5. Render reads `render.yaml` and sets up the web service + Postgres database automatically

The `SECRET_KEY` is auto-generated. `DATABASE_URL` is wired from the managed Postgres instance.

## Environment Variables

| Variable | Default | Description |
|---|---|---|
| `SECRET_KEY` | `change-me-in-production` | Django secret key |
| `DJANGO_SETTINGS_MODULE` | `config.settings.development` | Settings module |
| `DATABASE_URL` | — | Postgres connection string (production) |
| `ALLOWED_HOSTS` | — | Comma-separated allowed hosts (production) |

## Adding a New App

```bash
mkdir -p apps/myapp
python manage.py startapp myapp apps/myapp
```

Then update `apps/myapp/apps.py` to set `name = "apps.myapp"` and add `"apps.myapp"` to `INSTALLED_APPS` in `config/settings/base.py`.
