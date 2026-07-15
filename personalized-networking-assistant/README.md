# 🤝 Personalized Networking Assistant

An AI-powered web application that helps users create meaningful and personalized conversation starters for professional and social networking events.

The application analyzes event descriptions, identifies important topics, generates tailored conversation prompts based on user interests, provides quick fact verification using Wikipedia, and maintains conversation and feedback history to improve the networking experience.

---

# 📌 Project Overview

Networking events can be challenging, especially when starting conversations with new people. This project aims to make networking easier by generating intelligent conversation starters that align with:

- User interests
- Event themes
- Professional background
- Current topics and technologies

The application is built using:

- **FastAPI** for the backend API
- **Streamlit** for the frontend interface
- **Google Gemini API** for intelligent text generation
- **Wikipedia API** for fact verification
- **Pytest** for automated testing

---

# 🚀 Features

## 🎯 Personalized Conversation Generation

Users provide:

- Personal Bio
- Event Description
- Interests

The system generates customized conversation starters relevant to the event and the user's interests.

### Example

**Input**

```text
Bio:
ECE Student interested in Artificial Intelligence

Event:
AI and Sustainable Healthcare Conference

Interests:
Artificial Intelligence, Healthcare, Robotics
```

**Generated Starters**

```text
How do you see AI transforming healthcare in the coming years?

What challenges do you think sustainable healthcare systems face today?

What inspired your interest in robotics and intelligent systems?
```

---

## 🔍 Event Theme Analysis

The assistant analyzes event descriptions and identifies important topics such as:

- Artificial Intelligence
- Healthcare
- Sustainability
- Business
- Technology
- Education
- Innovation
- Climate Change
- Urban Planning
- Blockchain

These themes are used to generate more meaningful conversation prompts.

---

## 📚 Topic Research & Fact Checker

Users can quickly verify information about:

- Technologies
- Companies
- Organizations
- Famous personalities
- Research topics

using the Wikipedia API.

### Example

**Input**

```text
Artificial Intelligence
```

**Output**

```text
Status: Verified

Summary:
Artificial intelligence is intelligence demonstrated by machines and computer systems.

Wikipedia URL:
https://en.wikipedia.org/wiki/Artificial_intelligence
```

---

## 🕓 Conversation History

The application stores previous networking sessions.

Features:

- View previously generated conversations
- Reload earlier sessions
- Track networking preparation history

Storage:

```text
app/data/history.json
```

---

## 👍 Feedback System

Users can rate generated conversation starters.

Features:

- Store user feedback
- Track useful suggestions
- Improve personalization experience

Storage:

```text
app/data/feedback.json
```

---

# 🏗️ System Architecture

```text
User
 │
 ▼
Streamlit Frontend
 │
 ▼
FastAPI Backend
 │
 ├── Event Analyzer
 ├── Conversation Generator
 ├── Fact Checker
 ├── History Logger
 └── Feedback Logger
 │
 ▼
JSON Storage
```

---

# 🛠️ Technology Stack

## Backend
- FastAPI
- Pydantic
- Uvicorn

## Frontend
- Streamlit

## AI & APIs
- Google Gemini API
- Wikipedia API

## Testing
- Pytest

## Language
- Python 3.11+

## Storage
- JSON File Storage

---

# 📂 Project Structure

```text
personalized-networking-assistant
│
├── app
│   ├── api
│   ├── data
│   ├── models
│   └── services
│
├── frontend
│
├── tests
│
├── requirements.txt
├── pytest.ini
├── README.md
└── .gitignore
```

---

# ⚙️ Installation

## 1. Clone Repository

```bash
git clone <https://github.com/GiriSai17/personalized-networking-assistant>
cd personalized-networking-assistant
```

---

## 2. Create Virtual Environment

```bash
python -m venv venv
```

### Windows

```bash
venv\Scripts\activate
```

### Linux / macOS

```bash
source venv/bin/activate
```

---

## 3. Install Dependencies

```bash
pip install -r requirements.txt
```

---

## 4. Configure Environment Variables

Create a `.env` file:

```env
GEMINI_API_KEY=your_api_key_here
```

---

# ▶️ Running the Application

The project requires two terminals.

## Terminal 1 – Start FastAPI

```bash
uvicorn app.main:app --reload
```

Backend:

```text
http://127.0.0.1:8000
```

Swagger Documentation:

```text
http://127.0.0.1:8000/docs
```

---

## Terminal 2 – Start Streamlit

```bash
streamlit run frontend/streamlit_app.py
```

Frontend:

```text
http://localhost:8501
```

---

# 🔌 API Endpoints

| Method | Endpoint | Description |
|--------|-----------|-------------|
| POST | `/analyze-event` | Analyze event themes |
| POST | `/generate-conversation` | Generate conversation starters |
| POST | `/fact-check` | Verify a topic |
| GET | `/history` | Retrieve conversation history |
| POST | `/feedback` | Save user feedback |
| GET | `/feedback-history` | Retrieve feedback records |

---

# 🧪 Testing

Run all tests:

```bash
pytest
```

Expected Output:

```text
6 passed
```

Test Coverage:

- API testing
- Event analyzer testing
- Fact checker testing

---

# 🔄 Application Workflow

```text
User Input
     │
     ▼
Event Analysis
     │
     ▼
Theme Extraction
     │
     ▼
Conversation Generation
     │
     ▼
Results Display
     │
     ├── Save History
     └── Collect Feedback
```

---

# 🔮 Future Improvements

- User authentication
- Database integration (SQLite/PostgreSQL)
- Semantic search and embeddings
- User profiles and preferences
- Cloud deployment
- Docker support
- CI/CD pipeline
- Advanced personalization using memory

---

# 👨‍💻 Team

**Project:** Personalized Networking Assistant

**Team Lead**
- Mandapati Giri Sai Bhujanga Rao

**Members**
- Kattoju Arun Kumar
- Konala Raj Kumar
- Reddy Sivani

---

# 📄 License

This project was developed as part of the **Google Cloud Generative AI Program – SmartBridge Group Project**.