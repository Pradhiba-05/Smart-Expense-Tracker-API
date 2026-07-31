<div align="center">

#  Smart Expense Tracker API

### A RESTful API built with **FastAPI** to manage personal expenses

<p>
  <img src="https://img.shields.io/badge/Python-3.10+-3776AB?style=for-the-badge&logo=python&logoColor=white">
  <img src="https://img.shields.io/badge/FastAPI-0.116+-009688?style=for-the-badge&logo=fastapi&logoColor=white">
  <img src="https://img.shields.io/badge/Pytest-Tested-success?style=for-the-badge&logo=pytest">
  <img src="https://img.shields.io/badge/Storage-JSON-orange?style=for-the-badge">
</p>

**Software Engineering Apprenticeship 2026 – Take Home Assignment**

</div>

---

# 📖 Overview

The **Smart Expense Tracker API** is a RESTful backend application developed using **Python** and **FastAPI**.

It allows users to manage their daily expenses through simple API endpoints while storing data in a local **JSON file** (no database required).

The project is lightweight, easy to run, and follows a modular folder structure for better maintainability.

---

# ✨ Features

| Feature | Description |
|---------|-------------|
| ➕ Add Expense | Create a new expense with title, amount, category and date |
| 📋 View Expenses | Retrieve all saved expenses |
| 📂 Filter by Category | View expenses for a specific category |
| 💰 Total Expenses | Calculate the total amount spent |
| 📊 Category Total | Calculate total expenses within a category |
| ❌ Delete Expense | Delete an expense using its ID |
| 📄 Swagger Documentation | Interactive API documentation |
| ✅ Automated Testing | API tested using Pytest |

---

# 🛠 Tech Stack

| Technology | Purpose |
|------------|---------|
| Python | Programming Language |
| FastAPI | REST API Framework |
| Pydantic | Data Validation |
| Uvicorn | ASGI Server |
| JSON | Local Data Storage |
| Pytest | API Testing |

---

# 📁 Project Structure

```text
expense-tracker-api/
│
├── README.md
├── AI_NOTES.md
├── requirements.txt
├── expenses.json
│
├── src/
│   ├── main.py
│   ├── models.py
│   ├── routes.py
│   └── storage.py
│
└── tests/
    ├── test_api.py
    └── __init__.py
```

---

# 🚀 Installation

## 1. Clone the Repository

```bash
git clone https://github.com/your-username/expense-tracker-api.git
```

## 2. Move into the Project

```bash
cd expense-tracker-api
```

## 3. Create a Virtual Environment

```bash
python -m venv venv
```

## 4. Activate the Virtual Environment

### Windows

```bash
venv\Scripts\activate
```

### Linux / macOS

```bash
source venv/bin/activate
```

## 5. Install Dependencies

```bash
pip install -r requirements.txt
```

---

# ▶️ Running the Server

Start the FastAPI development server:

```bash
uvicorn src.main:app --reload
```

Server URL:

```
http://127.0.0.1:8000
```

Interactive Swagger Documentation:

```
http://127.0.0.1:8000/docs
```

---

# 🧪 Running the Tests

Execute:

```bash
pytest
```

Expected Output:

```
==================== 6 passed ====================
```

---

# 📌 API Endpoints

| Method | Endpoint | Description |
|---------|----------|-------------|
| POST | `/expenses` | Add a new expense |
| GET | `/expenses` | Retrieve all expenses |
| GET | `/expenses/category/{category}` | Filter expenses by category |
| GET | `/expenses/total` | Calculate total expenses |
| GET | `/expenses/total/{category}` | Calculate total by category |
| DELETE | `/expenses/{expense_id}` | Delete an expense |

---

# 📝 Example Request

### POST `/expenses`

```json
{
    "title": "Pizza",
    "amount": 250,
    "category": "Food",
    "date": "2026-07-31"
}
```

---

# ✅ Example Response

```json
{
    "id": 1,
    "title": "Pizza",
    "amount": 250,
    "category": "Food",
    "date": "2026-07-31"
}
```

---

# 🔍 Testing the API

After starting the server:

Open

```
http://127.0.0.1:8000/docs
```

Swagger UI allows you to:

- Add a new expense
- Retrieve all expenses
- Filter by category
- Calculate total expenses
- Calculate category totals
- Delete an expense

No additional software such as Postman is required.

---

# 📂 Data Storage

The application stores expense records inside:

```
expenses.json
```

No external database is required.

---

# 📈 Project Highlights

- ✔ Modular project structure
- ✔ RESTful API design
- ✔ JSON-based storage
- ✔ FastAPI automatic validation
- ✔ Interactive Swagger documentation
- ✔ Automated unit testing
- ✔ Clean and maintainable code

---

# 📜 Assignment Requirements Checklist

| Requirement | Status |
|-------------|--------|
| Add Expense | ✅ |
| View Expenses | ✅ |
| Filter by Category | ✅ |
| Calculate Total Expenses | ✅ |
| Calculate Total by Category | ✅ |
| Delete Expense | ✅ |
| Local JSON Storage | ✅ |
| README | ✅ |
| AI_NOTES | ✅ |
| Test Suite | ✅ |
| Swagger Documentation (Bonus) | ✅ |

---

<div align="center">

## 🎉 Project Completed Successfully

**Developed as part of the Software Engineering Apprenticeship 2026 Take-Home Assignment**

⭐ Thank you for reviewing this project.

</div>