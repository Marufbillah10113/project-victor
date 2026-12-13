# Project Victor — Flask Edition

This version keeps the same premium purple interface and uses Python Flask to serve the app
and validate the final selection.

## Run on Ubuntu / Linux

```bash
cd project-victor-flask
python3 -m venv .venv
source .venv/bin/activate
pip install -r requirements.txt
python app.py
```

Open http://127.0.0.1:5000 in your browser.

## What Python does here

- Serves the website at `/`.
- Receives the three dropdown selections at `/api/complete`.
- Validates that all choices are present and returns a confirmation.
- Does not store the selected answers.

The browser still uses HTML, CSS and JavaScript for the visual interface and button animation.
