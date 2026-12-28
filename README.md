# copilot-proficiency-lab

## Learning progress report

Create a UTF-8 JSON file containing an array of activities. Each activity must
have a non-empty string `title` and a `status` of `planned` or `done`:

```json
[
  {"title": "Read the tutorial", "status": "done"},
  {"title": "Practice", "status": "planned"}
]
```

Run the report with Python (no third-party dependencies are required):

```sh
python progress.py activities.json
```

The report prints the total, planned, and done counts. Invalid input is reported
on standard error with a nonzero exit status.

Run the tests with:

```sh
python -m unittest discover -s tests
```