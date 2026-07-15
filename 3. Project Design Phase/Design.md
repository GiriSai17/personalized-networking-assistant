# Project Design Phase

# Project Title

**Personalized Networking Assistant**

# System Overview

The Personalized Networking Assistant is an AI-powered web application that assists users in preparing for networking events by generating personalized conversation starters, providing topic research, storing conversation history, and collecting user feedback.

The system follows a modular architecture consisting of a frontend, backend services, and local data storage.

---

# System Architecture

```text
                     User
                       |
                       v
              Streamlit Frontend
                       |
                       v
                FastAPI Backend
                       |
       ---------------------------------
       |               |               |
       v               v               v
Event Analyzer   Conversation     Topic Research
                  Generator         Assistant
                       |
             ------------------
             |                |
             v                v
      History Logger    Feedback Logger
             |
             v
      JSON Local Storage
```

---

# Architecture Description

## Frontend Layer

**Technology:** Streamlit

Responsibilities:

* Accept user inputs.
* Display generated conversation starters.
* Display topic research results.
* Display conversation history and feedback.
* Provide download functionality.

---

## Backend Layer

**Technology:** FastAPI

Responsibilities:

* Process API requests.
* Perform event analysis.
* Generate conversation starters.
* Verify topics using Wikipedia.
* Manage history and feedback storage.

---

## Service Layer

### Event Analyzer

* Extracts important themes from event descriptions.
* Identifies major topics and keywords.

### Conversation Generator

* Uses user information and event themes to generate personalized conversation starters.

### Topic Research Assistant

* Retrieves topic summaries from Wikipedia.

### History Logger

* Stores generated conversation sessions.

### Feedback Logger

* Stores user ratings and comments.

---

# Module Design

## Module 1: Event Analysis

### Input

* Event Description

### Processing

* Analyze event context.
* Extract themes.

### Output

* List of identified themes.

---

## Module 2: Conversation Generation

### Input

* User Bio
* Interests
* Event Themes

### Processing

* Generate personalized conversation prompts.

### Output

* Conversation starters.

---

## Module 3: Topic Research

### Input

* Topic Name

### Processing

* Search Wikipedia.
* Retrieve summary and reference link.

### Output

* Topic summary and URL.

---

## Module 4: History Management

### Input

* Generated conversations.

### Processing

* Save history in JSON format.

### Output

* Historical conversation records.

---

## Module 5: Feedback Management

### Input

* Rating
* Comments

### Processing

* Save feedback in JSON format.

### Output

* Feedback records.

---

# Data Flow Diagram (Level 0)

```text
User
 |
 |----> Event Description
 |----> User Interests
 |
 v
Personalized Networking Assistant
 |
 |----> Theme Analysis
 |----> Conversation Generation
 |----> Topic Research
 |
 v
Results Display
 |
 |----> History Storage
 |----> Feedback Storage
```

---

# Sequence of Operations

1. User enters event details and interests.
2. The backend analyzes the event.
3. Themes are extracted.
4. Conversation starters are generated.
5. Results are displayed.
6. User may perform topic research.
7. Generated conversations are saved.
8. User can submit feedback.

---

# Database Design

The project uses local JSON storage instead of a traditional database.

## History Storage

**File:** `history.json`

Stores:

* Bio
* Interests
* Event description
* Themes
* Conversation starters
* Timestamp

## Feedback Storage

**File:** `feedback.json`

Stores:

* Event
* Rating
* Comments
* Timestamp

---

# API Design

| Method | Endpoint                 | Description                    |
| ------ | ------------------------ | ------------------------------ |
| GET    | `/`                      | Health Check                   |
| POST   | `/analyze-event`         | Analyze event themes           |
| POST   | `/generate-conversation` | Generate conversation starters |
| POST   | `/fact-check`            | Topic research using Wikipedia |
| GET    | `/history`               | Retrieve history               |
| POST   | `/feedback`              | Save feedback                  |
| GET    | `/feedback-history`      | Retrieve feedback history      |

---

# Design Goals

* Simple and modular architecture.
* Easy maintenance and scalability.
* Separation of frontend and backend.
* Reusable service components.
* User-friendly interface.
* Extensible design for future enhancements.
