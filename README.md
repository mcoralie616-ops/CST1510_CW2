# 🌍 Earthquake Data App — CST1510 Coursework 2

**Student:** Coralie Marie Mia Allyson Valerie (M0112916)  
**Module:** CST1510 — Software Development Project  
**Programme:** BSc Computer Science  
GITHUB LINK https:https://github.com/mcoralie616-ops/CST1510_CW2
---

## 📌 Overview

The **Earthquake Data App** is a Python and Streamlit web application that fetches recent global earthquake data from the USGS API, stores it in a local SQLite database, and lets users explore, manage, visualise, and ask questions about the data using an AI assistant.

Users can:
- Register and log in securely (passwords hashed with `bcrypt`)
- View, search, filter, and sort earthquake records
- View interactive summary metrics and charts on a dashboard
- Add, edit, and delete earthquake records (CRUD)
- Chat with an AI assistant about the dataset

---

## 📊 Data Source

- **Source:** USGS Earthquake API (`https://earthquake.usgs.gov/fdsnws/event/1/query`)
- **Format:** GeoJSON (`minmagnitude=2.5`, `limit=500`)
- **Columns stored:** `time`, `place`, `mag`

---

## 📁 Project Structure

```text
CST1510_CW2/
├── app_model/
│   ├── ai.py              # AI client & dataset summary builder (Groq / OpenAI)
│   ├── db.py              # SQLite connection helper
│   ├── records.py         # Earthquake CRUD & search functions
│   ├── schema.py          # Creates the users table
│   ├── session.py         # Streamlit login session state
│   └── users.py           # Registration, bcrypt hashing, login & migration
├── DATA/
│   ├── app.db             # Local SQLite database (generated)
│   └── raw.csv            # Downloaded earthquake dataset (generated)
├── pages/
│   ├── ask_ai.py          # AI chat page
│   ├── dashboard.py       # Charts and summary metrics
│   ├── data.py            # View, search, filter, sort data
│   └── manage.py          # Add, edit, delete rows
├── tests/
│   └── test_project.py    # Automated pytest checks (offline)
├── fetch_data.py          # Fetches data from the USGS API -> DATA/raw.csv
├── load_data.py           # Loads CSV into SQLite & migrates users
├── main.py                # Home page (Login / Register)
├── requirements.txt       # Python dependencies
└── README.md
