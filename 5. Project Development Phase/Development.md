# Project Development Phase

# Project Title

**Personalized Networking Assistant**

# Introduction

The Personalized Networking Assistant was developed as an AI-powered web application to help users prepare for professional and social networking events. The system generates personalized conversation starters, provides topic research capabilities, stores conversation history, and collects user feedback.

The application follows a modular architecture consisting of a FastAPI backend and a Streamlit frontend.

---

# Development Environment

## Programming Language

* Python 3.11+

## Backend Framework

* FastAPI

## Frontend Framework

* Streamlit

## APIs and Libraries

* Google Gemini API
* Wikipedia API
* Requests
* Pydantic
* Pandas

## Testing Framework

* Pytest

## Development Tools

* Visual Studio Code
* Git
* GitHub

---

# System Modules

## Module 1: Event Analyzer

### Purpose

Analyze the event description and identify important themes and topics.

### Input

* Event description

### Output

* List of event themes

### Implementation

The module processes the event description and extracts themes that are later used to generate personalized conversation starters.

---

## Module 2: Conversation Generator

### Purpose

Generate meaningful and personalized networking questions.

### Input

* User bio
* Interests
* Event themes

### Output

* Conversation starters

### Implementation

The module uses AI-based text generation to create context-aware conversation prompts that help users start meaningful discussions during networking events.

---

## Module 3: Topic Research Assistant

### Purpose

Provide quick background information about important topics.

### Input

* Topic name

### Output

* Topic summary
* Wikipedia reference link

### Implementation

The module communicates with the Wikipedia API and retrieves concise information that users can review before attending networking events.

---

## Module 4: Conversation History Management

### Purpose

Store previously generated networking sessions.

### Input

* Event details
* Themes
* Generated conversation starters

### Output

* History records

### Implementation

The application stores data locally in JSON format and allows users to review previous sessions.

---

## Module 5: Feedback Management

### Purpose

Collect user opinions about generated suggestions.

### Input

* Rating
* Comments

### Output

* Feedback records

### Implementation

User feedback is stored in a JSON file and can be reviewed later to understand user satisfaction.

---

# Backend Development

The backend was developed using FastAPI.

## Implemented APIs

| Method | Endpoint                 | Description                     |
| ------ | ------------------------ | ------------------------------- |
| GET    | `/`                      | Health Check                    |
| POST   | `/analyze-event`         | Analyze event themes            |
| POST   | `/generate-conversation` | Generate conversation starters  |
| POST   | `/fact-check`            | Research topics using Wikipedia |
| GET    | `/history`               | Retrieve conversation history   |
| POST   | `/feedback`              | Save feedback                   |
| GET    | `/feedback-history`      | Retrieve feedback history       |

---

# Frontend Development

The user interface was developed using Streamlit.

## Features Implemented

* User profile section
* Event description input
* Conversation generation
* Topic research assistant
* Conversation history viewer
* Feedback form
* Download conversation starters
* API health monitoring

---

# Data Storage

The application uses local JSON files.

## Files Used

### history.json

Stores:

* Event details
* User interests
* Themes
* Generated conversation starters
* Timestamp

### feedback.json

Stores:

* Rating
* Comments
* Timestamp

---

# Project Structure

```text id="8zb2w7"
app/
├── api/
├── models/
├── services/
└── data/

frontend/
└── streamlit_app.py

tests/
├── test_api.py
├── test_event.py
└── test_fact.py
```

---

# Error Handling

The application includes:

* Input validation using Pydantic.
* Exception handling for API failures.
* Wikipedia lookup failure handling.
* Empty input validation.
* Timeout handling for external requests.

---

# Development Challenges

## Challenge 1

Generating meaningful and context-aware conversation starters.

### Solution

Integrated AI-powered text generation.

---

## Challenge 2

Handling unavailable or invalid Wikipedia topics.

### Solution

Implemented proper exception handling and user-friendly messages.

---

## Challenge 3

Maintaining a clean and modular project structure.

### Solution

Separated the application into services, routes, models, and frontend components.

---

# Outcome

The development phase successfully delivered:

* An interactive web application.
* AI-powered conversation generation.
* Topic research functionality.
* History and feedback management.
* Automated testing support.
* Modular and maintainable architecture.
