from fastapi import APIRouter, HTTPException
from src.models import Expense, ExpenseCreate
from src.storage import load_expenses, save_expenses

router = APIRouter(
    prefix="",
    tags=["Expenses"]
)


@router.post(
    "/expenses",
    response_model=Expense,
    summary="Add a new expense",
    description="Create and save a new expense in the local JSON file."
)
def add_expense(expense: ExpenseCreate):
    expenses = load_expenses()

    new_id = 1
    if expenses:
        new_id = max(item["id"] for item in expenses) + 1

    new_expense = {
        "id": new_id,
        "title": expense.title,
        "amount": expense.amount,
        "category": expense.category,
        "date": str(expense.date)
    }

    expenses.append(new_expense)
    save_expenses(expenses)

    return new_expense


@router.get(
    "/expenses",
    summary="View all expenses",
    description="Retrieve all saved expenses."
)
def get_expenses():
    return load_expenses()


@router.get(
    "/expenses/category/{category}",
    summary="Filter expenses by category",
    description="Return all expenses belonging to a specific category."
)
def get_expenses_by_category(category: str):
    expenses = load_expenses()

    filtered = [
        expense
        for expense in expenses
        if expense["category"].lower() == category.lower()
    ]

    return filtered


@router.get(
    "/expenses/total",
    summary="Calculate total expenses",
    description="Calculate the total amount spent across all expenses."
)
def get_total_expenses():
    expenses = load_expenses()

    total = sum(expense["amount"] for expense in expenses)

    return {
        "total": total
    }


@router.get(
    "/expenses/total/{category}",
    summary="Calculate total by category",
    description="Calculate the total amount spent in a specific category."
)
def get_total_by_category(category: str):
    expenses = load_expenses()

    total = sum(
        expense["amount"]
        for expense in expenses
        if expense["category"].lower() == category.lower()
    )

    return {
        "category": category,
        "total": total
    }


@router.delete(
    "/expenses/{expense_id}",
    summary="Delete an expense",
    description="Delete an expense using its unique ID."
)
def delete_expense(expense_id: int):
    expenses = load_expenses()

    for expense in expenses:
        if expense["id"] == expense_id:
            expenses.remove(expense)
            save_expenses(expenses)

            return {
                "message": "Expense deleted successfully."
            }

    raise HTTPException(
        status_code=404,
        detail="Expense not found."
    )