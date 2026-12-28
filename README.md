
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


## Quickstart

### Prerequisites

- Python 3 installed on your computer.

### Get the project

Clone the repository:

```powershell
git clone https://github.com/cotigobbo/localisation-QA.git
```

Move into the project directory:

```powershell
cd localisation-QA
```

### Run the checker

```powershell
py check_translations.py
```

### Check the results

After running the checker, the terminal displays the number of localisation issues found and the location of the generated report.

Open `qa_report.csv`, saved in the same folder as `check_translations.py`, to review the detected issues.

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
