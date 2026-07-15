# Project Executable Files

# Project Title

**Personalized Networking Assistant**

# Introduction

This document describes the executable files and steps required to run the Personalized Networking Assistant application.

The project consists of two major components:

1. FastAPI Backend Server
2. Streamlit Frontend Application

---

# Project Structure

```text
Personalized-Networking-Assistant/
│
├── app/
│   ├── api/
│   ├── data/
│   ├── models/
│   ├── services/
│   └── main.py
│
├── frontend/
│   └── streamlit_app.py
│
├── tests/
├── requirements.txt
├── README.md
├── .env.example
└── pytest.ini
```

---

# Software Requirements

* Python 3.11 or above
* FastAPI
* Streamlit
* Uvicorn
* Google Gemini API Key
* Internet Connection

---

# Installation Steps

## Step 1: Clone the Repository

```bash
git clone <https://github.com/GiriSai17/personalized-networking-assistant>
cd Personalized-Networking-Assistant
```

---

## Step 2: Create Virtual Environment

### Windows

```bash
python -m venv venv
venv\Scripts\activate
```

### Linux / macOS

```bash
python3 -m venv venv
source venv/bin/activate
```

---

## Step 3: Install Dependencies

```bash
pip install -r requirements.txt
```

---

## Step 4: Configure Environment Variables

Create a `.env` file in the project root.

Example:

```env
GEMINI_API_KEY=your_api_key_here
```

---

# Running the Backend Server

Start the FastAPI application:

```bash
uvicorn app.main:app --reload
```

Backend URL:

```text
http://127.0.0.1:8000
```

Swagger Documentation:

```text
http://127.0.0.1:8000/docs
```

---

# Running the Frontend Application

Open another terminal and run:

```bash
streamlit run frontend/streamlit_app.py
```

Frontend URL:

```text
http://localhost:8501
```

---

# Executable Files

## Backend Entry File

```text
app/main.py
```

Purpose:

* Starts the FastAPI server.
* Registers all API routes.

---

## Frontend Entry File

```text
frontend/streamlit_app.py
```

Purpose:

* Launches the Streamlit web application.
* Provides the user interface.

---

# API Endpoints

| Method | Endpoint                 | Purpose                        |
| ------ | ------------------------ | ------------------------------ |
| GET    | `/`                      | Health Check                   |
| POST   | `/analyze-event`         | Analyze event themes           |
| POST   | `/generate-conversation` | Generate conversation starters |
| POST   | `/fact-check`            | Topic research                 |
| GET    | `/history`               | Retrieve conversation history  |
| POST   | `/feedback`              | Save user feedback             |
| GET    | `/feedback-history`      | Retrieve feedback history      |

---

# Running Automated Tests

Execute:

```bash
pytest -v
```

Expected Result:

```text
6 passed
```

---

# Output Files Generated

## Conversation History

```text
app/data/history.json
```

Stores:

* User bio
* Interests
* Event description
* Themes
* Generated conversation starters
* Timestamp

---

## Feedback Records

```text
app/data/feedback.json
```

Stores:

* Event
* Rating
* Comments
* Timestamp

---

# Conclusion

The Personalized Networking Assistant can be executed locally by running the FastAPI backend and Streamlit frontend simultaneously. The project is lightweight, easy to deploy, and provides an interactive platform for generating personalized networking conversation starters and researching topics before professional events.
