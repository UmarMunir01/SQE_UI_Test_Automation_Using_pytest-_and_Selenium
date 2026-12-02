# Test Automation Strategy & Coverage

## 1. Framework Architecture

The test suite is built with **pytest** and **Selenium WebDriver** using the **Page Object Model (POM)** design pattern:

- **`tests/conftest.py`** — Shared application and database fixtures (`app`, `client`, `user_factory`) providing an isolated temporary SQLite database per test with automatic teardown.
- **`tests/selenium_fixtures.py`** — Session-scoped WebDriver fixture (`browser_session`), per-test state cleanup fixture (`browser`), and threaded local WSGI server fixture (`live_server`) running on an ephemeral port (`127.0.0.1:0`). Automatically detects installed browsers (`chrome`, `brave`, `edge`, `firefox`) or uses `SELENIUM_BROWSER`.
- **`tests/pages/`** — Reusable Page Object classes (`BasePage`, `SignInPage`, `SignUpPage`, `TodoPage`, `ProfilePage`) encapsulating all locators (`By.*`), explicit waits (`WebDriverWait` + `expected_conditions`), and UI interactions away from test assertions.
- **`tests/ui/conftest.py`** — Reusable POM and authentication workflow fixtures (`sign_in_page`, `sign_up_page`, `todo_page`, `profile_page`, `authenticated_user`, `authenticated_todo_page`).

---

## 2. Unit Test Suite (`tests/unit/` — 126 Cases)

The unit suite applies Equivalence Class Partitioning (ECP) and Boundary Value Analysis (BVA) across helper utilities, domain models, and service-layer business logic, covering positive, negative, and boundary/error cases:

| Application module / function | Cases | ECP and BVA coverage |
| --- | ---: | --- |
| `app.utils.helpers.validate_email` | 10 | Five valid address classes and five missing/malformed address classes. |
| `app.utils.helpers.sanitize_input` | 10 | `None`, empty and whitespace input, plain text, HTML escaping, script/style removal, quotes, ampersands, and non-string input. |
| `app.utils.helpers.validate_password_strength` | 10 | Valid passwords at the six-character minimum and longer; missing, below-minimum, letterless, and digitless values. |
| `app.models` (`User`, `Note`) | 10 | Zero/partial/full completion note count partitions, completed vs. pending queries, `to_dict()` serialization, and `format_date()` valid/`None` boundary cases. |
| `UserService.validate_user_data` | 10 | Username lengths 1, 2, 150, and 151; valid/invalid email and password; optional and mismatched confirmation. |
| `UserService.create_user` | 10 | Valid minimum/maximum values; invalid email, username, password, confirmation; duplicate email and username. |
| `UserService.authenticate_user` | 8 | Correct and missing users, correct/wrong passwords, blank values, whitespace, and case mismatch. |
| `UserService.user_exists` | 6 | Existing email, existing username, both, neither, empty values, and case mismatch. |
| `UserService.get_user_by_id` | 6 | Existing ID and negative, zero, nearby missing, and far out-of-range IDs. |
| `NoteService.create_note` | 10 | Content lengths 1, 2, 9,999, 10,000, and 10,001; empty, whitespace, missing, and sanitized-away content. |
| `NoteService.delete_note` | 6 | Own note, another user's note, missing/zero/negative IDs, and repeated deletion. |
| `NoteService.toggle_complete` | 8 | One through six toggles plus missing ID and another user's note. |
| `NoteService.get_user_notes` | 6 | All, complete, and pending filters for two users. |
| `NoteService.get_note_by_id` | 6 | Owned note, no owner filter, wrong owner, missing/zero/negative IDs. |
| `NoteService.update_note` | 10 | Normal, trimmed, one-character, Unicode, and 10,000-character updates; blank values, wrong owner, and missing note. |
| **Total unit cases** | **126** | |

---

## 3. Selenium UI Test Suite (`tests/ui/` — 16 Cases)

| Workflow module | Cases | End-to-end browser coverage |
| --- | ---: | --- |
| `tests/ui/test_authentication.py` | 9 | Valid sign-up, password mismatch error, short username validation, duplicate account rejection, valid sign-in, wrong password error, unauthenticated protected-route redirects, sign-in/sign-up cross-navigation, and logout with flash confirmation. |
| `tests/ui/test_todo_workflow.py` | 5 | Initial empty state and zero counters, adding todos with flash and counter assertions, modal editing, complete/incomplete status toggling with counter updates, and deletion restoring empty state. |
| `tests/ui/test_profile_workflow.py` | 2 | Profile account info (`username`, `email`) and live completion rate statistics (`50.0%`), plus navigation back to Todo List and logout from Profile. |
| **Total Selenium UI cases** | **16** | |

**Combined automated suite: 142 pytest cases (126 unit + 16 Selenium UI).**
