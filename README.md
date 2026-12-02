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
  unit/          # Unit tests (helpers, models, user & note services)
  ui/            # Selenium browser workflow tests (auth, todos, profile)
  pages/         # Page Object Model classes (Base, SignIn, SignUp, Todo, Profile)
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
python -m pytest -v -m unit tests/unit
```

### Run browser UI tests

```bash
python -m pytest -v -m ui tests/ui
```

### Browser configuration

By default (`SELENIUM_BROWSER=auto`), the test suite automatically detects an installed browser (`chrome`, `brave`, `edge`, or `firefox`). You can also explicitly select one via `SELENIUM_BROWSER`:

- `auto` (default)
- `chrome`
- `brave`
- `edge`
- `firefox`

For headless browser execution, set `SELENIUM_HEADLESS=true`. Optional action pacing for live demos can be set via `SELENIUM_ACTION_DELAY` (default `0`).

## 📋 Test Coverage

The automated suite contains **142 pytest test cases** (**126 unit** + **16 Selenium UI**):

| Test Area | Cases | Coverage |
|---|---:|---|
| Unit Testing (`tests/unit/`) | 126 | `helpers`, `User`/`Note` models, `UserService`, and `NoteService` (positive, negative, ECP & BVA boundaries) |
| Authentication UI (`tests/ui/test_authentication.py`) | 9 | Sign up, sign in, validation/duplicate errors, protected route redirects, auth navigation, and logout |
| Todo Browser Workflow (`tests/ui/test_todo_workflow.py`) | 5 | Empty state, add, modal edit, complete/incomplete toggle, dashboard counters, and delete |
| Profile Browser Workflow (`tests/ui/test_profile_workflow.py`) | 2 | Account metadata, completion rate metrics, navigation back to todos, and profile logout |
| Page Objects & Fixtures (`tests/pages/`, `tests/conftest.py`) | — | Strict POM (`BasePage`, `SignInPage`, `SignUpPage`, `TodoPage`, `ProfilePage`) with explicit `WebDriverWait` and isolated DB/server fixtures |

The UI tests use Selenium WebDriver and the Page Object Model (POM) to separate page locators and explicit-wait interactions from test assertions.

For detailed test design, see `tests/TEST_STRATEGY.md`.

## ☁️ Continuous Integration

GitHub Actions automatically runs both the `pytest` unit suite and the headless Chrome Selenium POM UI suite on **pushes**, **pull requests targeting `main`**, and **merges into `main`**.

The CI workflow uses a Python version matrix (`3.10`, `3.11`, `3.12`, `3.13`), installs dependencies with pip caching, and executes the `pytest` unit tests and headless Chrome Selenium UI tests in dedicated steps.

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
