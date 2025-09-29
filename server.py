from fastapi import FastAPI, HTTPException
from datetime import date
import dbhelper
from typing import List
from pydantic import BaseModel

class Expense(BaseModel):
    amount: float
    category: str
    notes: str

app = FastAPI()

class DateRange(BaseModel):
    start_date: date
    end_date: date


@app.get("/expenses/{expense_date}", response_model=List[Expense])
def get_expense(expense_date: date):
    expenses = dbhelper.fetch_expenses_for_date(expense_date)
    if expenses is None:   # ✅ fixed: was checking `Expense` (the class) instead of `expenses` (the result)
        raise HTTPException(status_code=500, detail="Failed to retrieve expenses from the database.")
    return expenses   # ✅ missing return statement


@app.post("/expenses/{expense_date}")
def add_or_update_expense(expense_date: date, expenses: List[Expense]):
    # dbhelper.delete_expenses_for_date(expense_date)
    for expense in expenses:
        dbhelper.insert_expenses(expense_date, expense.amount, expense.category, expense.notes)

    return {"message": "Expenses updated successfully"}   # ✅ fixed indentation (was inside loop)


@app.post("/analytics/")
def get_analytics(date_range: DateRange):
    data = dbhelper.fetch_expense_summary(date_range.start_date, date_range.end_date)

    if data is None:
        raise HTTPException(status_code=500, detail="Failed to retrieve expense summary from the database")

    total = sum([row['total'] for row in data])

    breakdown = {}   
    for row in data:
        percentage = (row['total'] / total) * 100 if total != 0 else 0
        breakdown[row['category']] = {
            "total": row['total'],
            "percentage": percentage
        }
    return breakdown   
