import mysql.connector
from contextlib import contextmanager

# Context manager for DB connection and cursor
@contextmanager
def get_db_cursor(commit=False):
    connection = mysql.connector.connect(
        host="gateway01.ap-northeast-1.prod.aws.tidbcloud.com",
        user="sHko5Aw2xGnXkUQ.root",
        password="ehuUHjJ2LESvPNcf",
        database="test",
        port=4000,
    )

    if connection.is_connected():
        print("Connection successful")
    else:
        print("Connection failed")
        yield None
        return

    cursor = connection.cursor(dictionary=True)
    yield cursor
    if commit:
    
     connection.commit()

    cursor.close()
    connection.close()


def fetch_all_records():
    with get_db_cursor() as cursor:
        cursor.execute("SELECT * FROM expenses")
        expenses = cursor.fetchall()
        for expense in expenses:
            print(expense)


def fetch_expenses_for_date(expense_date):
    with get_db_cursor() as cursor:  # <-- added parentheses
        # Use correct column name from your table
        cursor.execute("SELECT * FROM expenses WHERE expense_date = %s", (expense_date,))
        expenses = cursor.fetchall()
        for expense in expenses:
            print(expense)


def insert_expenses(expense_date, amount, category, notes):
    with get_db_cursor(commit=True) as cursor:
        query = """
        INSERT INTO expenses (expense_date, amount, category, notes)
        VALUES (%s, %s, %s, %s)
        """
        cursor.execute(query, (expense_date, amount, category, notes))
        print("Expense inserted successfully.")


def show_columns():
    with get_db_cursor() as cursor:
        if cursor is None:
            return
        cursor.execute("SHOW COLUMNS FROM expenses")
        columns = cursor.fetchall()
        for col in columns:
            print(col)

def delete_expenses_for_date(expense_date):
    with get_db_cursor(commit=True) as cursor:
        cursor.execute("DELETE FROM expenses WHERE expense_date=%s", (expense_date,))
        print(f"Deleted expenses for {expense_date}")




if __name__ == "__main__":
    #fetch_all_records()
    
    
   #insert_expenses("2024-08-20", 300, "Food", "panipuri")
   print("***expenses for 8/20*******")
   fetch_expenses_for_date("2024-08-20")
   print("***delete for 8/20*******") 
   delete_expenses_for_date("2024-08-20")
   print("***again fetch expense for 8/20*******")
   fetch_expenses_for_date("2024-08-20")

    
