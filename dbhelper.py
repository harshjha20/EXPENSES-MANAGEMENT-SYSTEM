import mysql.connector
from contextlib import contextmanager
from logging_setup import setup_logger


logger = setup_logger('dbhelper')


@contextmanager
def get_db_cursor(commit=False):
    connection = mysql.connector.connect(
        host="gateway01.ap-northeast-1.prod.aws.tidbcloud.com",
        user="sHko5Aw2xGnXkUQ.root",
        password="ehuUHjJ2LESvPNcf",
        database="test",
        port=4000,
    )

    cursor = connection.cursor(dictionary=True)
    yield cursor
    if commit:
        connection.commit()

    cursor.close()
    connection.close()


def fetch_expenses_for_date(expense_date):
    with get_db_cursor() as cursor: 
        cursor.execute("SELECT * FROM expenses WHERE expense_date = %s", (expense_date,))
        expenses = cursor.fetchall()
        return expenses
    

def delete_expenses_for_date(expense_date):
    with get_db_cursor(commit=True) as cursor:
        cursor.execute("DELETE FROM expenses WHERE expense_date=%s", (expense_date,))
        print(f"Deleted expenses for {expense_date}")


def insert_expenses(expense_date, amount, category, notes):
    with get_db_cursor(commit=True) as cursor:
        cursor.execute(
            "INSERT INTO expenses (expense_date, amount, category, notes) VALUES (%s, %s, %s, %s)",
            (expense_date, amount, category, notes)
        )
         
  
def fetch_expense_summary(start_date,end_date):
    with get_db_cursor(commit=True) as cursor:
     cursor.execute(
         '''SELECT category, SUM(amount) as total
            FROM expenses WHERE expense_date
            BETWEEN  %s and %s
            GROUP BY category;''',
        (start_date,end_date)
     )

    
     data = cursor.fetchall()
     return data

import os
import sys
if __name__ == "__main__":
    expenses = fetch_expenses_for_date("2024-08-30")
    print(expenses)
    # delete_expenses_for_date("2024-09-30")
    summary = fetch_expense_summary("2024-08-01","2024-08-05")
    for record in summary:
        print(record)