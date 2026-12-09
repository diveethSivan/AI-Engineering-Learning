# Live Cricket Score Automation using Playwright

## Project Overview

This project is developed as part of Week 1 – Day 3, Assignment 2 of the Social Eagle Gen AI Architect Program.

The application automates the extraction of cricket scores from Cricbuzz using Python and Playwright. It identifies match details, classifies match statuses, displays the results in the terminal and captures screenshots automatically.

## Features

- Automated browser navigation using Playwright.
- Dynamic element waiting without hardcoded sleep statements.
- Extraction of cricket scores and match details.
- Match status classification using regular expressions and conditional logic.
- Detection of live cricket matches.
- Handling scenarios where no live matches are detected.
- HTTP response status validation.
- Automatic screenshot generation.
- Exception handling and diagnostic screenshots for timeout errors.
- Automatic browser closure after execution.

## Technologies Used

- Python
- Playwright
- Chromium
- Regular Expressions (Regex)
- Git and GitHub

## Project Structure

```text
Assignment 2 - playwright/
├── cricbuzz_score.py
├── requirements.txt
├── README.md
├── score.png
├── first_match.png
└── terminal_output.png
```

## Installation and Setup

### Step 1: Create a virtual environment

```bash
