# Requirement Analysis

## Project Title

**Personalized Networking Assistant**

## Introduction

The Personalized Networking Assistant is an AI-powered web application that helps users prepare for professional and social networking events by generating personalized conversation starters based on event descriptions and user interests.

The application also provides topic research using Wikipedia, stores conversation history, and collects user feedback to improve the user experience.

---

# Functional Requirements

## FR-1: Event Analysis

* The system shall accept an event description from the user.
* The system shall identify important themes and topics related to the event.

## FR-2: Conversation Starter Generation

* The system shall generate personalized conversation starters based on:

  * User bio
  * User interests
  * Event description
* The system shall display multiple conversation suggestions.

## FR-3: Topic Research Assistant

* The system shall allow users to search for topics.
* The system shall retrieve a summary and reference link from Wikipedia.

## FR-4: Conversation History

* The system shall save previously generated conversations.
* The system shall allow users to view their history.

## FR-5: Feedback System

* The system shall allow users to rate generated suggestions.
* The system shall store feedback and comments.

## FR-6: Download Feature

* The system shall allow users to download generated conversation starters.

---

# Non-Functional Requirements

## Performance

* API responses should be generated within a few seconds.
* The application should handle multiple requests efficiently.

## Reliability

* The system should handle invalid input gracefully.
* Error messages should be displayed appropriately.

## Usability

* The user interface should be simple and easy to understand.
* The application should require minimal user interaction.

## Maintainability

* The project should follow a modular architecture.
* Components should be easy to update and extend.

## Portability

* The application should run on Windows, Linux, and macOS.

## Security

* Environment variables such as API keys should be stored securely using a `.env` file.

---

# Software Requirements

* Python 3.11+
* FastAPI
* Streamlit
* Uvicorn
* Pytest
* Google Gemini API
* Wikipedia API
* Visual Studio Code or PyCharm
* Git and GitHub

---

# Hardware Requirements

## Minimum Requirements

* Processor: Intel i3 or equivalent
* RAM: 4 GB
* Storage: 10 GB free space
* Internet connection

## Recommended Requirements

* Processor: Intel i5 or higher
* RAM: 8 GB or higher
* SSD storage
* Stable internet connection

---

# Input Requirements

## User Inputs

* Professional Bio (Optional)
* Interests (Optional)
* Event Description
* Topic for Research
* Feedback Rating and Comments

---

# Output Requirements

## System Outputs

* Event themes
* Personalized conversation starters
* Topic summaries and reference links
* Conversation history
* Feedback records

---

# Assumptions

* Users have internet connectivity.
* The Google Gemini API service is available.
* Wikipedia contains information for the requested topics.

---

# Constraints

* Topic information depends on Wikipedia availability.
* Generated conversation quality depends on the event description provided by the user.
* Local JSON storage is used instead of a database.

---

# Expected Benefits

* Helps users prepare for networking events.
* Improves confidence in professional conversations.
* Provides quick access to background information.
* Encourages continuous improvement through feedback and history tracking.
