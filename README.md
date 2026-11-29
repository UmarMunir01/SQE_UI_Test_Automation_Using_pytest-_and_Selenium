# 📝 TodoList (Flask)

A clean Flask notes and to-do app with authentication, note CRUD, completion tracking, profile statistics, and a small JSON API.

> [!TIP]
> This project is intentionally lightweight: SQLite by default, Tailwind via CDN, and no frontend build step.

## ✨ Features

- 🔐 User auth: sign up, sign in, logout, protected routes
- 🗒️ Notes CRUD: create, edit, delete, mark complete/incomplete
- 📊 Profile dashboard: total, completed, pending, completion rate
- ⚙️ JSON API for note read/update/delete/toggle flows
- 📱 Responsive UI with Jinja2 templates + TailwindCSS + Font Awesome

## ⚙️ Tech Stack

- Backend: Flask, Flask-Login, Flask-SQLAlchemy, SQLite
- Frontend: Jinja2, TailwindCSS (CDN), Font Awesome
- Testing: pytest, Selenium
- CI: GitHub Actions

## 📁 Project Structure

```text
app/
  api/           # Route blueprints
  services/      # Business logic
  templates/     # Jinja templates
  utils/         # Helpers & error handlers
  db.py          # SQLAlchemy init
  models.py      # User, Note models
tests/
  unit/          # Unit tests
  ui/            # Browser workflow tests
  pages/         # Page Object Model classes
  TEST_STRATEGY.md
  conftest.py
  selenium_fixtures.py
.github/
  workflows/
    ci.yml       # GitHub Actions workflow
run.py           # App entrypoint
requirements.txt
README.md
```

## 🚀 Quick Start

### 1. Install dependencies

```bash
python -m venv .venv

# Windows
.venv\Scripts\activate

# macOS/Linux
source .venv/bin/activate

pip install -r requirements.txt
```

### 2. Configure environment

Create `.env` from `.env.example` and update values.

```env
KEY=your_secret_key
DB_NAME=instance/todolist.db
HOST=0.0.0.0
PORT=5000
DEBUG=true
```

### 3. Run the app

```bash
python run.py
```

Open `http://localhost:5000`.

## 🧪 Testing

This project uses **pytest** for automated testing and **Selenium** for browser-based UI testing.

### Install test dependencies

```bash
pip install -r requirements.txt
```

### Run all tests

```bash
python -m pytest -v
```

### Run unit tests

```bash
python -m pytest -v tests/unit
```

### Run browser UI tests

```bash
python -m pytest -v tests/ui
```

### Browser configuration

The Selenium browser can be selected using the `SELENIUM_BROWSER` environment variable.

Supported browsers:

- `brave`
- `chrome`
- `edge`

For headless browser execution, set `SELENIUM_HEADLESS=true`.

The selected browser must be installed and available to Selenium.

## 📋 Test Coverage

The automated test suite includes the following areas:

| Test Area | Coverage |
|---|---|
| Unit Testing | Notes-related functionality |
| Authentication UI | Sign up, sign in, validation, and logout |
| Todo Browser Workflow | Add, edit, complete, and delete todos |
| Test Fixtures | Test database, application, and browser setup |

The UI tests use Selenium and the Page Object Model to interact with the application through a real browser.

For more information, see `tests/TEST_STRATEGY.md`.

## ☁️ Continuous Integration

GitHub Actions automatically runs the test suite when code is pushed to `main` or a pull request is created for `main`.

The CI workflow uses a Python version matrix:

- Python 3.10
- Python 3.11
- Python 3.12
- Python 3.13

It checks out the repository, installs dependencies, and runs the pytest test suite.

Workflow file: `.github/workflows/ci.yml`.

## 🌐 Main Routes

### Web

- `GET /`, `POST /`: Home page + add note (login required)
- `POST /edit-note/<id>`: Update note
- `POST /delete-note/<id>`: Delete note
- `POST /complete-note/<id>`: Toggle completion
- `GET/POST /signin`: Sign in
- `GET/POST /signup`: Register
- `GET /logout`: Logout
- `GET /profile`: User profile

### API

- `GET /api/notes?completed=true|false`: List notes by status
- `GET /api/notes/<id>`: Get note details

## ☁️ Deployment Notes

- SQLite file is created automatically.
- On Vercel environments, DB is stored in `/tmp/todolist.db`.
- For production, use a strong `KEY` and run behind a production WSGI server.

## 🖼️ Demo Screenshots

| Sign In | Sign Up |
| :---: | :---: |
| ![Sign In](./app/static/images/signin.png) | ![Sign Up](./app/static/images/signup.png) |

| Home | Profile |
| :---: | :---: |
| ![Home](./app/static/images/og-preview.png) | ![Profile](./app/static/images/profile.png) |

---

Made by Knguyen1411b
