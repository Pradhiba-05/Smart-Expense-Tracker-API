from fastapi import FastAPI
from src.routes import router

app = FastAPI(
    title=" Smart Expense Tracker API",
    description="""
A simple REST API built using **FastAPI** to manage personal expenses.

### Features
- ➕ Add an Expense
- 📋 View All Expenses
- 📂 Filter by Category
- 💵 Calculate Total Expenses
- 📊 Calculate Total by Category
- ❌ Delete an Expense

Data is stored locally in a JSON file.
""",
    version="1.0.0",
    contact={
        "name": "Software Engineering Apprenticeship Submission"
    },
)

app.include_router(router)


@app.get(
    "/",
    tags=["Home"],
    summary="Welcome"
)
def home():
    return {
        "message": "Welcome to Smart Expense Tracker API",
        "documentation": "/docs",
        "version": "1.0.0"
    }