# Source Code

## Project Title

**Personalized Networking Assistant**

---

## Source Code Repository

The complete source code for the project is maintained using Git and GitHub.

### Repository Link

```text
https://github.com/GiriSai17/personalized-networking-assistant
```

---

## Source Code Contents

The repository contains the following components:

### Backend

* FastAPI application
* API routes
* Service layer
* Data models
* Logging modules

### Frontend

* Streamlit user interface
* User input forms
* Result display components
* History and feedback views

### Data Storage

* `history.json`
* `feedback.json`

### Testing

* API tests
* Event analyzer tests
* Fact checker tests

### Documentation

* Project documentation files
* Installation instructions
* Project structure information

---

## Project Structure

```text
Personalized-Networking-Assistant/
│
├── app/
│   ├── api/
│   ├── data/
│   ├── models/
│   └── services/
│
├── frontend/
│
├── tests/
│
├── docs/
│
├── requirements.txt
├── README.md
├── pytest.ini
├── .env.example
└── .gitignore
```

---

## How to Run the Project

### Clone the Repository

```bash
git clone https://github.com/GiriSai17/personalized-networking-assistant.git
cd personalized-networking-assistant
```

### Create Virtual Environment

```bash
python -m venv venv
```

### Activate Virtual Environment

Windows:

```bash
venv\Scripts\activate
```

Linux/Mac:

```bash
source venv/bin/activate
```

### Install Dependencies

```bash
pip install -r requirements.txt
```

### Start Backend Server

```bash
uvicorn app.main:app --reload
```

### Start Frontend

```bash
streamlit run frontend/streamlit_app.py
```

---

## Running Tests

```bash
pytest
```

Expected Result:

```text
6 passed
```

---

## Version Control

The project uses:

* Git
* GitHub

for source code management, version tracking, and collaboration among team members.

---

## Conclusion

The source code repository contains the complete implementation of the Personalized Networking Assistant, including backend services, frontend interface, testing modules, and documentation required for development, deployment, and future enhancements.
