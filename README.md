# University Research Opportunity Portal

Computer Networks, Assignment 01 — BS AI 5A.

Name: Bakht Nassar
Roll No: 22P-9364.

**GitHub Repository: https://github.com/BakhtNassar/research-opportunity-portals**

## What this project does

Faculty can create, list, view, edit, close/reopen, and delete research opportunities.
The frontend calls a Flask REST API using `fetch`. Every CRUD operation uses MySQL;
there are no hard-coded opportunity records in the frontend and no localStorage or
in-memory database substitute. Example records exist only as Postman request bodies.

Stack: Python 3.10+, Flask, PyMySQL, MySQL, HTML, CSS, vanilla JavaScript.
No Node.js installation or frontend build is needed.

## Folder layout

- `app.py`: routes, input validation, parameterized SQL, and error handling.
- `static/index.html`, `styles.css`, `app.js`: frontend.
- `database/schema.sql`: database and table creation; preserves existing rows.
- `.env.example`: configuration template, without real credentials.
- `requirements.txt`: Python dependencies.
- `postman/Research_Portal.postman_collection.json`: 10 ordered requests and assertions.
- `tests/test_validation.py`: automated checks without a database.
- `tests/integration_smoke.py`: real HTTP/database CRUD check.
- `docs/EXPLANATION.md`: design explanation and viva preparation.
- `docs/DEMO_SCRIPT.md`: one-minute recording plan.
- `docs/VERIFICATION.md`: checks completed and checks still pending.

## Windows setup (PowerShell)

### 1. Extract and open the project folder

Right-click the downloaded ZIP and choose **Extract All**. Open the extracted
`research-opportunity-portal` folder: it must contain `app.py` and `requirements.txt`.
Click the File Explorer address bar, type `powershell`, and press Enter.
All commands below run inside this folder. If `python` is not recognized but the
Python launcher is installed, use `py` instead for the first command.

### 2. Install Python dependencies

```powershell
python -m venv .venv
.\.venv\Scripts\python.exe -m pip install -r requirements.txt
Copy-Item .env.example .env
```

There is no need to activate the environment or change PowerShell execution policy.

### 3. Create the database

Start your MySQL server. In MySQL Workbench, connect to your local server, open
`database/schema.sql`, and execute the whole file using the lightning-bolt button.
If using XAMPP, start its MySQL service, open phpMyAdmin, choose Import, select
`database/schema.sql`, and run it. XAMPP commonly provides MariaDB; the schema
uses compatible basic SQL, but use MySQL if your instructor requires that engine.

For a command-line installation, open the MySQL client and run (adjust the path):

```sql
SOURCE C:/path/to/research-opportunity-portal/database/schema.sql;
```

Open `.env` in Notepad and set the username and password for **your own** database:

```dotenv
DB_HOST=127.0.0.1
DB_PORT=3306
DB_USER=root
DB_PASSWORD=your_local_database_password
DB_NAME=research_portal
PORT=5000
```

`your_local_database_password` above is a placeholder, not a supplied password.
If your local account uses an empty password, leave `DB_PASSWORD=` blank.
For MySQL accounts requiring RSA authentication support, install the optional extra:

```powershell
.\.venv\Scripts\python.exe -m pip install "PyMySQL[rsa]==1.1.2"
```

### 4. Start the server and open the frontend

```powershell
.\.venv\Scripts\python.exe app.py
```

Leave the terminal open. Open **http://127.0.0.1:5000** in your browser.
Do not double-click `index.html`; Flask serves both the frontend and API.
An empty database should initially display an empty-state message. Fill the form
to create an opportunity; it should immediately appear in the list. Restarting
the server does not erase saved opportunities.

For Linux/macOS, use `python3 -m venv .venv`, `.venv/bin/python -m pip install -r requirements.txt`,
`cp .env.example .env`, and `.venv/bin/python app.py`. Database setup is the same.

## API contract

| Method | Endpoint | Success | Purpose |
|---|---|---|---|
| POST | `/api/opportunities` | 201 | Create an opportunity |
| GET | `/api/opportunities` | 200 | Return an array of all opportunities |
| GET | `/api/opportunities/:id` | 200 | Return one complete opportunity |
| PUT | `/api/opportunities/:id` | 200 | Replace the editable fields |
| DELETE | `/api/opportunities/:id` | 200 | Delete and return a confirmation |

Errors: 400 for invalid input, 404 for a missing record/route, 500 for unexpected
server/database failures. Success records include a generated integer `id`.
Dates are returned as `YYYY-MM-DD`. POST also returns a `Location` header.

Use `Content-Type: application/json` for POST and PUT. Both require **all nine
editable fields**; PUT is a complete update, not a partial patch. Do not send `id`
in a request body. The frontend retrieves the full record before changing status.

```json
{
  "title": "Urdu Text Classification",
  "description": "Evaluate Urdu text classifiers on a supervised research project.",
  "research_area": "Natural Language Processing",
  "faculty_name": "Dr. Example Faculty",
  "department": "Computer Science",
  "required_skills": "Python, NLP, basic machine learning",
  "available_positions": 2,
  "application_deadline": "2027-12-31",
  "status": "Open"
}
```

Validation: nonblank text, title up to 200 characters, research area/faculty/
department up to 120, description up to 5000, skills up to 2000; positions must be
an integer 1–10000; deadline must be a real ISO date with year 1000–9999; status
must be exactly `Open` or `Closed`. Past dates are allowed for historical entries.
Closing is explicit; the application does not automatically close expired entries.
Unknown body fields are rejected. Invalid JSON produces 400.

## Postman demonstration

1. Start MySQL and the Python server.
2. Import `postman/Research_Portal.postman_collection.json` into Postman.
3. The collection variable `base_url` defaults to `http://127.0.0.1:5000`.
4. Run the collection in its listed order using Collection Runner, or send each
   request in order. The first three requests store `id1`, `id2`, and `id3` automatically.
5. Requests create three records, list all, get one, update one, close one, delete
   the third, request the deleted ID (404), and send missing fields (400).
6. Inspect the test results. The last two error responses are expected to pass.
7. Refresh the frontend: two records remain, including the first in Closed status.
   Running the collection again creates another set of records; remove unwanted
   demo records through the frontend when finished.

## Automated checks

From a second PowerShell window in the project folder:

```powershell
.\.venv\Scripts\python.exe -m unittest discover -s tests -v
```

This runs 12 database-independent tests. One deliberately simulates a database
failure, so a logged exception during that test is expected; the final result
should be `OK`.

With MySQL configured and `app.py` running, execute:

```powershell
.\.venv\Scripts\python.exe tests\integration_smoke.py
```

This sends real HTTP requests, verifies three creates, retrieval, updates, closing,
deletion, 404 and 400 responses, and cleans up its own rows. It does not replace
the assignment's required Postman/Bruno demonstration. See `docs/VERIFICATION.md`
for the distinction between checks run here and checks that remain pending.

## GitHub and meaningful commits

No remote GitHub repository or development history is supplied. Create a repository
on your account, ensure the instructor can access it, and paste its real link at
the top of this README. Do not submit an example URL.

The assignment requires meaningful commits during development. As you review,
run, understand, and adapt this project, commit real work at actual milestones
(for example database setup, backend fixes, frontend improvements, and test results).
Do not invent or backdate a development history. To start tracking the project:

```powershell
git init
git add .gitignore .env.example requirements.txt database app.py
git commit -m "Add MySQL schema and research opportunity API"
```

After reviewing and adapting the frontend, commit it; after completing your tests
and documentation, commit those changes. Create an empty remote repository, then
use the actual URL displayed by GitHub (replace YOUR_USERNAME):

```powershell
git branch -M main
git remote add origin https://github.com/YOUR_USERNAME/research-opportunity-portal.git
git push -u origin main
```

Never commit `.env`, `.venv`, database credentials, tokens, or private keys.
`.gitignore` already excludes `.env` and `.venv`. `.env.example` is safe to track
because it contains no actual credentials.

## Submission checklist

- [ ] Verify name, registration number, and class.
- [ ] Run all operations against your local MySQL database.
- [ ] Run the Postman collection and inspect passing assertions.
- [ ] Review and understand the code; follow your instructor's assistance policy.
- [ ] Include your accessible GitHub repository URL in this README.
- [ ] Record a real demonstration lasting no more than 60 seconds; see the script.
- [ ] Put `demo.mp4` in the submission or supply its accessible URL above.
- [ ] Repackage source, schema, Postman collection, README, and video/link in one ZIP.
- [ ] Exclude `.env`, `.venv`, caches, and credentials from the final ZIP.

The supplied ZIP is named using the known details: `22P_9364_Bakht_Nassar_BAI_5A.zip`.
Change it if your instructor requires a different spelling of the assignment's
`P24_0000_NAME_CLASS.zip` pattern.

## Troubleshooting and scope

- **500 / database unavailable:** start MySQL; check `.env`, port, account access,
  and whether `schema.sql` has been executed. The server terminal logs the cause.
- **Access denied:** use your database account's correct password, not an invented one.
- **Module not found:** install dependencies with the same `.venv` Python used to run the app.
- **Port already in use:** change `PORT` in `.env`, the browser URL, and Postman `base_url`.
- **Postman 404 before creating:** run requests 01–03 first to set the IDs.
- **Validation fails on PUT:** include all editable fields, without `id`.

This is a local coursework application. Authentication, faculty ownership,
student applications, file uploads, and deployment are outside the supplied
assignment requirements. The server binds to localhost and debug mode is off.
