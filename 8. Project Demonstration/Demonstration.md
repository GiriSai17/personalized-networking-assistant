# Project Demonstration

# Project Title

**Personalized Networking Assistant**

---

# Team Information

| Name                            | Role        |
| ------------------------------- | ----------- |
| Mandapati Giri Sai Bhujanga Rao | Team Lead   |
| Kattoju Arun Kumar              | Team Member |
| Konala Raj Kumar                | Team Member |
| Reddy Sivani                    | Team Member |

---

# Project Description

The **Personalized Networking Assistant** is an AI-powered web application designed to help users prepare for professional and social networking events by generating personalized conversation starters.

The system analyzes event information, identifies important themes, generates relevant networking questions based on user interests, verifies topics using Wikipedia, stores previous conversations, and collects user feedback.

The application is developed using **FastAPI** and **Streamlit** with a modular architecture consisting of separate API, service, frontend, and testing layers.

---

# Technologies Used

* Python 3.11+
* FastAPI
* Streamlit
* Google Gemini API
* Wikipedia API
* Pydantic
* Pytest
* Git & GitHub

---

# Features Demonstrated

## 1. Personalized Conversation Generation

Demonstration includes:

* Entering user bio
* Entering event description
* Adding personal interests
* Generating personalized networking conversation starters

---

## 2. Event Theme Analysis

The application:

* Analyzes event descriptions
* Extracts important themes and topics
* Provides relevant discussion areas for networking

---

## 3. Topic Research Assistant

The application provides:

* Topic search using Wikipedia
* Verification status
* Topic summary
* Reference URL

---

## 4. Conversation History Management

The system demonstrates:

* Saving generated conversations
* Storing previous sessions
* Viewing conversation history

Stored locally:

```
app/data/history.json
```

---

## 5. Feedback System

The feedback module demonstrates:

* Submitting ratings
* Adding comments
* Saving feedback records
* Reviewing feedback history

Stored locally:

```
app/data/feedback.json
```

---

# Demonstration Steps

## Step 1: Start Backend

Run the FastAPI server:

```bash
uvicorn app.main:app --reload
```

Backend URL:

```
http://127.0.0.1:8000
```

---

## Step 2: Start Frontend

Run the Streamlit application:

```bash
streamlit run frontend/streamlit_app.py
```

Frontend URL:

```
http://localhost:8501
```

---

## Step 3: Application Workflow

The demonstration covers the following workflow:

1. Enter user profile information.
2. Enter an event description.
3. Add user interests.
4. Generate conversation starters.
5. Analyze extracted event themes.
6. Use the Topic Research Assistant.
7. View generated conversation history.
8. Submit feedback.
9. View feedback records.
10. Execute automated tests using Pytest.

---

# Screenshots Included

The demonstration covers:

* Application Home Page
* Conversation Generation Interface
* Generated Conversation Results
* Topic Research Assistant
* Conversation History
* Feedback System

---

# Project Repository

GitHub Repository:

```
https://github.com/GiriSai17/personalized-networking-assistant
```

---

# Demonstration Video

The project demonstration video is included in this folder.

File:

```
Demo_Video.mp4
```

The video demonstrates:

* Project overview
* Application architecture
* FastAPI backend execution
* Streamlit frontend execution
* Personalized conversation generation
* Event theme analysis
* Wikipedia topic research
* Conversation history management
* Feedback submission and review
* Pytest execution results

---

# Test Results

Automated testing was performed using Pytest.

Result:

```
6 Passed
0 Failed
```

Test coverage includes:

* API endpoint testing
* Event analyzer testing
* Wikipedia fact checker testing

---

# Conclusion

The **Personalized Networking Assistant** successfully demonstrates how Artificial Intelligence can support professional networking by generating meaningful conversation starters, analyzing event topics, providing quick topic research, and maintaining user interaction history.

The application is fully functional, tested, and prepared for project demonstration and deployment.
