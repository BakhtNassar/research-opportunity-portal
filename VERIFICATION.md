# Verification record

## Completed in the preparation environment

- Installed the pinned Python application dependencies.
- Ran `python -m unittest discover -s tests -v`: 12 tests passed.
- Tests cover valid input, all missing fields, invalid positions, invalid dates,
  leap-year handling, blank/long titles, status values, unknown fields, malformed
  JSON, safe database-failure responses, unknown routes, and frontend file serving.
- Ran `node --check static/app.js`: passed JavaScript syntax validation.
- Parsed the exported Postman JSON and checked its 10-request sequence.

## Pending on your computer

- No MySQL server was available in the preparation environment. Live SQL execution,
  schema import, persistence, and the real HTTP/database smoke test were NOT run.
- The Postman collection was prepared but NOT executed in Postman/Bruno here.
- Interactive browser behavior and visual layout were NOT browser-tested here.
- A GitHub repository, actual GitHub link, and demonstration video are NOT included.

Run the supplied integration script and Postman collection against your configured
MySQL server, then demonstrate create/view/edit/close/delete in the browser. Treat
these checks as required before submission, not as already-completed test evidence.
