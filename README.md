# Clinical Trial Data Validation API — Project 1

Built for the **MS Clinical Research — AI Development Associate** role (Bangalore).

## What the job posting asks for (and what this project proves)

| Posting requirement | This project |
|---|---|
| Integrate AI/ML: data validation | Checks every row for missing values |
| Anomaly detection | Flags out-of-range vitals and lab values |
| Reporting assistance | Writes a `validation_report.json` summary |
| Build and maintain APIs | Next step: wrap this in a Flask API (see below) |
| Automation of clinical trial data collection, monitoring, reporting | One command validates a whole file |
| Clinical research domain knowledge | Uses real trial-data rules (vitals, labs, subject IDs) |

## How to run

```bash
cd clinical-data-validation-api
python3 validate.py
```

No installs needed — only Python's built-in `csv` and `json` modules.

## API mode (Flask)

The same validation logic is now also a real web API — this is the "build and
maintain APIs" skill from the posting:

```bash
pip install -r requirements.txt
python3 app.py
# Open http://127.0.0.1:5000 in your browser
```

Endpoints:

| Method | Path | What it does |
|---|---|---|
| GET | `/` | Upload page (HTML form, works on desktop and mobile) |
| POST | `/validate` | Upload a CSV file, get the validation report back as JSON |
| GET | `/api/sample` | Validate the built-in sample data, get the report as JSON |

The upload page shows the result in the browser and the raw JSON underneath —
the same report the command-line tool writes to `validation_report.json`.

## What it finds in the sample data

- 1 duplicate subject (`S003` entered twice)
- 3 out-of-range values for `S004` (BP 185/110, glucose 150)
- 1 missing lab value (`S005`: glucose empty)

## Next steps (in order)

1. **Turn it into an API** — ✅ done: `app.py` (Flask) with an upload page and
   JSON endpoints. Flask is on the posting's good-to-have list.
2. **Add a simple web page** — ✅ done: the upload page in `app.py` (responsive).
3. **Add the AI document summarizer** — Project 2: send a clinical document to an AI API and get a summary. (Document processing + API keys.)
