# Design explanation and viva notes

## Problem and solution

Research openings are scattered across emails, messaging groups, and noticeboards.
The portal stores them in one MySQL table and provides a single faculty interface.
Each opportunity has a unique generated ID and all nine required editable fields.

## Request flow

1. A faculty member fills the browser form.
2. JavaScript validates basic HTML constraints and sends JSON using `fetch`.
3. Flask validates the body again. The browser cannot bypass server validation.
4. PyMySQL executes a parameterized SQL statement against MySQL.
5. The transaction commits and Flask returns JSON and an HTTP status code.
6. The frontend fetches the current list and displays the stored records.

Viewing a record uses a separate GET-by-ID call, so the full details come from the
API. Editing fills the form from that API response and sends PUT. Closing retrieves
the complete record, changes `status`, removes `id`, and sends PUT. Deletion asks
for confirmation, sends DELETE, and refreshes the list.

## Database choices

- `id` is an unsigned auto-increment primary key; the frontend never assigns it.
- `VARCHAR` stores bounded short text, while `TEXT` stores descriptions and skills.
- `DATE` stores the deadline without time-zone ambiguity.
- `ENUM` restricts status to Open/Closed. The backend also validates it.
- A CHECK constrains positions to positive values where the engine enforces CHECK.
- Application validation supplies the same protection regardless of older engine behavior.
- InnoDB provides transactions; writes commit only after their SQL succeeds.
- An UPDATE first locks/looks up the row, so unchanged updates still return 200
  and a missing row correctly returns 404.

## Why a REST API?

The browser and backend communicate through URLs and standard HTTP methods.
The representation exchanged is JSON. POST creates, GET reads, PUT updates all
editable fields, and DELETE removes. The same API can be called from Postman or
another future client without copying database logic into the frontend.

## Status-code examples

| Code | Example |
|---|---|
| 200 | List, retrieve, update, or delete succeeds |
| 201 | New opportunity is stored |
| 400 | Missing title, invalid date, or non-integer positions |
| 404 | Opportunity was deleted or never existed |
| 500 | Database connection fails or an unexpected error occurs |

## Security and correctness choices

SQL uses `%s` placeholders with a separate values tuple, so user input is treated
as data. Dynamic column names are fixed application constants, not user input.
Text is inserted into the browser with `textContent`, avoiding interpretation of
user-entered HTML. Passwords are read from `.env`, which is excluded from Git.
Detailed exceptions stay in the server console; clients receive a generic message.
No login or faculty-specific permissions are implemented because they were not
specified. This project is scoped to a local demonstration.

## Questions you should be able to answer

**Why not store records in a JavaScript array?**
It would not satisfy persistence or the requirement that CRUD uses the database.

**What is the difference between 400 and 500?**
400 means the request data is invalid; 500 means the server could not process an
otherwise attempted operation because of an unexpected failure.

**Why validate on both sides?**
Browser validation helps the user immediately. Backend validation protects the
API when requests come from Postman, scripts, or modified browser code.

**Why return 201 after POST?**
It explicitly reports that a resource was created. The response contains its ID,
and the Location header identifies its retrieval URL.

**What happens after DELETE?**
The row is removed. A subsequent GET for the same ID returns 404.

**How does changing status work?**
It is an ordinary PUT that persists `Closed` or `Open` in the existing row.

**Where is the computer-networking aspect?**
The browser and API exchange HTTP requests and responses over TCP. The request
contains a method, URL, headers, and optionally JSON; the response contains a
status code, headers, and JSON. MySQL is accessed through a separate connection.

**What is not implemented?**
Authentication, ownership rules, deadline automation, student applications,
concurrent edit conflict detection, and production hosting.
