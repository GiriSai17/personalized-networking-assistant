# Project Testing

# Project Title

**Personalized Networking Assistant**

# Introduction

Testing was performed to ensure that all modules of the Personalized Networking Assistant work correctly and reliably. The application was tested using both manual testing and automated unit testing.

The project uses **Pytest** for automated testing of the backend services and API endpoints.

---

# Testing Objectives

* Verify that all API endpoints work correctly.
* Validate event analysis functionality.
* Verify topic research using Wikipedia.
* Ensure proper handling of valid and invalid inputs.
* Confirm that conversation generation works as expected.
* Ensure overall application stability.

---

# Testing Environment

| Item               | Details       |
| ------------------ | ------------- |
| Operating System   | Windows 10/11 |
| Python Version     | Python 3.11+  |
| Backend Framework  | FastAPI       |
| Frontend Framework | Streamlit     |
| Testing Framework  | Pytest        |

---

# Test Files

```text id="eh8zjv"
tests/
├── test_api.py
├── test_event.py
└── test_fact.py
```

---

# Unit Test Cases

## 1. API Testing

### Test Case: Home Endpoint

**Objective:** Verify that the application starts correctly.

**Input**

```text id="3c7lvn"
GET /
```

**Expected Result**

* Status Code: 200

**Status:** Passed ✅

---

### Test Case: Conversation Generation Endpoint

**Objective:** Verify that conversation starters are generated successfully.

**Input**

```text id="76h2pj"
POST /generate-conversation
```

**Expected Result**

* Status Code: 200
* Response contains:

  * themes
  * starters

**Status:** Passed ✅

---

## 2. Event Analysis Testing

### Test Case: AI Event Detection

**Input**

```text id="nuk24q"
AI and healthcare innovation conference
```

**Expected Result**

* At least one theme should be detected.
* Output should be a list.

**Status:** Passed ✅

---

### Test Case: Generic Event Detection

**Input**

```text id="ij32kb"
Future random meetup
```

**Expected Result**

* System should return default themes.

**Status:** Passed ✅

---

## 3. Topic Research Testing

### Test Case: Valid Topic Search

**Input**

```text id="d9xwvk"
Artificial intelligence
```

**Expected Result**

* Status should be:

```text id="gm20i7"
Verified
```

**Status:** Passed ✅

---

### Test Case: Invalid Topic Search

**Input**

```text id="f5e5vt"
xyzabcunknown123456
```

**Expected Result**

* Status should be:

```text id="89vz0j"
Not Found
```

**Status:** Passed ✅

---

# Manual Testing

The following functionalities were tested manually:

| Feature                 | Result |
| ----------------------- | ------ |
| Event analysis          | Passed |
| Conversation generation | Passed |
| Topic research          | Passed |
| Download feature        | Passed |
| Conversation history    | Passed |
| Feedback submission     | Passed |
| API health monitoring   | Passed |
| Invalid input handling  | Passed |

---

# Test Execution

Run the test suite using:

```bash
pytest -v
```

Expected output:

```text id="m8g16z"
==================
6 passed
==================
```

---

# Test Summary

| Test Category        | Total Tests | Passed | Failed |
| -------------------- | ----------- | ------ | ------ |
| API Tests            | 2           | 2      | 0      |
| Event Tests          | 2           | 2      | 0      |
| Topic Research Tests | 2           | 2      | 0      |

---

# Overall Result

All automated tests executed successfully and the application behaved as expected during manual testing. The system is stable and ready for deployment and demonstration.
