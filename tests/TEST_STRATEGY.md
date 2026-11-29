# Unit Test Strategy

The unit suite applies equivalence class partitioning (ECP) and boundary value analysis (BVA) to three existing application modules. Each parameterized row is collected by pytest as a separate test case. Database-backed service cases use a fresh SQLite database through the shared `app` fixture.

| Application module / function | Cases | ECP and BVA coverage |
| --- | ---: | --- |
| `app.utils.helpers.validate_email` | 10 | Five valid address classes and five missing/malformed address classes. |
| `app.utils.helpers.sanitize_input` | 10 | `None`, empty and whitespace input, plain text, HTML escaping, script/style removal, quotes, ampersands, and non-string input. |
| `app.utils.helpers.validate_password_strength` | 10 | Valid passwords at the six-character minimum and longer; missing, below-minimum, letterless, and digitless values. |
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
| **Total unit cases** | **116** |  |

The Selenium suite adds 9 end-to-end cases for supported signup, sign-in, logout, and note workflows. The combined suite contains **125 cases**.
