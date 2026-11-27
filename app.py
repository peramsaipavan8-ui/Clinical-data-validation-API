"""Clinical Trial Data Validation API — Flask wrapper for Project 1.

Turns the validation tool into a real web API, the way the MS Clinical
Research posting asks: "Build and maintain APIs and integrations between
internal systems" and "build new applications, dashboards, and automation tools".

Endpoints:
  GET  /              Upload page (HTML form, works on desktop and mobile)
  POST /validate      Upload a CSV file, get the validation report back as JSON
  GET  /api/sample    Validate the built-in sample data, get the report as JSON

How to run:
    pip install -r requirements.txt
    python3 app.py
    Open http://127.0.0.1:5000 in your browser.
"""
import csv
import io

from flask import Flask, jsonify, render_template_string, request

from validate import validate_csv_file, validate_rows

app = Flask(__name__)

UPLOAD_PAGE = """
<!DOCTYPE html>
<html lang="en">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>Clinical Data Validation API</title>
<style>
  body { font-family: Arial, sans-serif; max-width: 640px; margin: 2rem auto;
         padding: 0 1rem; color: #222; }
  h1 { font-size: 1.4rem; }
  form { margin: 1.5rem 0; }
  input[type=file] { display: block; margin: 0.5rem 0 1rem; }
  button { background: #1f3b63; color: #fff; border: none; padding: 0.6rem 1.2rem;
           font-size: 1rem; cursor: pointer; border-radius: 4px; }
  pre { background: #f4f4f4; padding: 1rem; overflow-x: auto; white-space: pre-wrap; }
  .ok { color: green; } .bad { color: #b00020; }
</style>
</head>
<body>
<h1>Clinical Trial Data Validation API</h1>
<p>Upload a trial-data CSV. The API checks it for missing values,
out-of-range vitals and lab values, and duplicate subjects.</p>
<form id="form">
  <input type="file" name="file" accept=".csv" required>
  <button type="submit">Validate file</button>
</form>
<p><a href="/api/sample">Try it without a file — validate the sample data</a></p>
<div id="result"></div>
<script>
document.getElementById('form').addEventListener('submit', async (e) => {
  e.preventDefault();
  const box = document.getElementById('result');
  box.innerHTML = '<p>Checking…</p>';
  const res = await fetch('/validate', { method: 'POST', body: new FormData(e.target) });
  const data = await res.json();
  if (data.error) { box.innerHTML = '<p class="bad">' + data.error + '</p>'; return; }
  let html = '<h2>Result</h2><p>Checked <b>' + data.total_rows_checked + '</b> rows. '
    + 'Found <b>' + data.total_issues_found + '</b> issues.</p>';
  if (data.issues.length === 0) {
    html += '<p class="ok">No issues — data looks clean.</p>';
  } else {
    html += '<ul>' + data.issues.map(i =>
      '<li><b>[' + i.type + ']</b> ' + i.subject + ': ' + i.detail + '</li>').join('') + '</ul>';
  }
  html += '<h3>Raw JSON</h3><pre>' + JSON.stringify(data, null, 2) + '</pre>';
  box.innerHTML = html;
});
</script>
</body>
</html>
"""


@app.route("/")
def home():
    """Upload page."""
    return render_template_string(UPLOAD_PAGE)


@app.route("/validate", methods=["POST"])
def validate():
    """Accept a CSV upload, return the validation report as JSON."""
    if "file" not in request.files:
        return jsonify({"error": "No file uploaded. Use the form field named 'file'."}), 400
    uploaded = request.files["file"]
    if uploaded.filename == "":
        return jsonify({"error": "Empty filename."}), 400
    text = uploaded.read().decode("utf-8", errors="replace")
    rows = list(csv.DictReader(io.StringIO(text)))
    if not rows:
        return jsonify({"error": "CSV has no data rows."}), 400
    return jsonify(validate_rows(rows))


@app.route("/api/sample")
def sample():
    """Validate the built-in sample data, return the report as JSON."""
    return jsonify(validate_csv_file("sample_data.csv"))


if __name__ == "__main__":
    app.run(host="127.0.0.1", port=5000, debug=False)
