# Automation Scripts

This repository contains a list of automation scripts that have been useful to me (and will still be) and may also help others :)

## Scripts

### `auto_pageant_loader`
Automatically loads your RSA key into Pageant on Windows (can be set up to run automatically during shell startup for the Python script).

### `custom-scripts`
One-off helpers for data wrangling and event/admin automation.

- **`csv-to-sql-updater.py`**: Reads a CSV of `table,column,id,value` rows and prints a matching `UPDATE` SQL statement for each row.
- **`extract-sub-to-csv.py`**: Connects to MongoDB, joins `submissions` with their `problems`, and exports the flattened records to CSV via pandas.
- **`luma-parser/luma-csv-to-json.py`**: Parses a Luma attendee CSV (`-f/--file`) and returns the name/email of `approved` registrants as a list of dicts.
- **`luma-parser/quickstart.py`**: Google Docs API starter — authenticates via OAuth (`credentials.json` → `token.json`) and reads a document by ID.

## Dependencies
- **`pyautogui`**: Automates GUI actions.
- **`python-dotenv`**: Loads environment variables from the `.env` file.
- **`pymongo`**: MongoDB client used by `extract-sub-to-csv.py`.
- **`pandas`**: CSV/dataframe export used by `extract-sub-to-csv.py`.
- **`google-api-python-client`, `google-auth-oauthlib`**: Google Docs API access used by `luma-parser/quickstart.py`.
