# Server Report

## Project Description

Server Report is a beginner Python automation project that reads server information from a JSON file, checks server health, identifies missing ownership tags, and generates a CSV report of servers with high CPU usage.

## Features

- Reads server information from `servers.json`.
- Counts running and stopped servers.
- Identifies servers without owner tags.
- Detects servers with CPU usage of 80% or higher.
- Exports high CPU servers into `report.csv`.
- Handles missing input files.

## Technologies Used

- Python 3.12
- JSON
- CSV
- Python standard library

## Project Structure

```text
server-report/
├── inventory.py
├── servers.json
├── report.csv
└── README.md
```

## Requirements

- Python 3.10 or newer.
- Visual Studio Code or another Python editor.

## How to Run

1. Clone or download this repository.
2. Open the project folder in your terminal.
3. Run:

```bash
python inventory.py
```

The program reads `servers.json`, displays the server inventory report, and creates `report.csv`.

## Expected Results

```text
Servers: 7
Running: 5
Stopped: 2
Missing owner tag: web-03, cache-01
High CPU (80%+): web-01, cache-01
Report saved to report.csv
```

## Author

Python Fundamentals & Automation Final Project. (Victor Ekong)