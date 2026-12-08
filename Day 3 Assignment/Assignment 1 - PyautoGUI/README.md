# Bengaluru Daily Weather Report Bot

## Project Overview

A Python-based desktop automation bot that automatically extracts Bengaluru weather information from a public website, generates a formatted Microsoft Excel report and captures a screenshot of the final report.

Developed as part of the Social Eagle Gen AI Architect Program — Day 3 Assignment.

## Features

- Automated Chrome browser navigation
- Weather data extraction using clipboard automation
- Weather data processing and transformation
- Dynamic date and time generation
- Temperature-based weather comment generation
- Microsoft Excel automation
- Automated report formatting
- Date-based Excel filename generation
- Automated screenshot capture
- Batch processing of Excel row data

## Technologies Used

- Python
- PyAutoGUI
- Pyperclip
- Microsoft Excel
- Google Chrome

## Installation

Install the required dependencies:

```bash
pip install -r requirements.txt
```

## Execution

```bash
python daily_report_bot.py
```

## Output

The automation generates:

- Excel report: `reports/daily_report_YYYY-MM-DD.xlsx`
- Screenshot: `screenshots/daily_report_YYYY-MM-DD.png`

## Prerequisites

- Windows operating system
- Python installed
- Google Chrome installed
- Microsoft Excel installed
- Active internet connection

## Known Limitations

- Excel startup automation uses screen-specific mouse coordinates.
- Browser and Excel must be visible on the primary monitor.
- Weather extraction depends on the website's text structure.
- Duplicate filename handling and comprehensive exception handling are planned improvements.

## Author

Diveeth S