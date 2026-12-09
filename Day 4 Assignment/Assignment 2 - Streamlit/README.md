# Student Grade Manager

Day 4 – Assignment 2 | Social Eagle – CAIE

An interactive student performance dashboard built with Python, Streamlit and Pandas. This project converts my Day 2 terminal-based Student Grade Manager into a browser-based application.

## Features

- Student name and mark entry using a Streamlit form
- Input validation and marks restricted to 0–100
- Automatic grade calculation
- Student records retained across script reruns using Session State
- Automatic form clearing and submission feedback
- Aligned, colour-coded student results table
- Average, highest and lowest marks displayed as metric cards
- Custom Dark Charcoal & Copper theme using TOML, HTML and CSS

## Grading scale

| Marks | Grade |
| --- | --- |
| 90–100 | A |
| 80–89 | B |
| 70–79 | C |
| 60–69 | D |
| 0–59 | E |

## Technologies

Python, Streamlit, Pandas, HTML, CSS and TOML.

## Project structure

```text
Assignment 2 - Streamlit/
├── .streamlit/
│   └── config.toml
├── grade_app.py
├── requirements.txt
└── README.md
```

## Setup and execution (Windows PowerShell)

Open a terminal in the assignment folder and run:

```powershell
python -m venv venv
.\venv\Scripts\Activate.ps1
pip install -r requirements.txt
streamlit run grade_app.py
```

If PowerShell blocks activation, run `Set-ExecutionPolicy -ExecutionPolicy RemoteSigned -Scope Process` and retry activation.

Open http://localhost:8501 in your browser.

## Challenge and solution

Initially, I stored student records in a normal Python list. Previous records disappeared on each form submission because Streamlit reruns the script. I resolved this by initializing the list in `st.session_state` and appending new records to it.

## Limitations

Records are retained within the current Streamlit session, not permanently stored in a database. Refreshing the browser or restarting the server may reset the records.

## Author

Diveeth S — AI Engineering Learning Journey
