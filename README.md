
# Localisation QA Checker

A Python tool that automatically checks JSON translation files
for common localisation errors and generates a CSV quality
assurance report.

## Features

- Detects missing translation keys.
- Identifies empty or whitespace-only translations.
- Detects placeholder mismatches.
- Checks repeated placeholder occurrences.
- Generates a CSV report of identified issues.

## Technologies

- Python
- JSON
- CSV
- pytest

## How to use

1. Install Python.
2. Place the source translations in `en.json`.
3. Place the target translations in `es.json`.
4. Run:

   ```powershell
   py check_translations.py
   ```

5. Open `qa_report.csv` to review the results.

## Running tests

Install pytest:

```powershell
py -m pip install pytest
```

Run the tests:

```powershell
py -m pytest -v
```

## Limitations

- Currently supports simple, flat JSON translation files.
- Assumes translation values are strings.
- Placeholder checking uses a basic curly-bracket pattern.
- Does not assess linguistic translation quality.
- Requires the expected input filenames.
