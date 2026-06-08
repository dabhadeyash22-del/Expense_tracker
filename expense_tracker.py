from openpyxl import Workbook, load_workbook
import os

FILE_NAME = "expenses.xlsx"

def create_file():
    if not os.path.exists(FILE_NAME):
        wb = Workbook()
        ws = wb.active
        ws.title = "Expenses"
        ws.append(["Date", "Category", "Expense Name", "Amount"])
        wb.save(FILE_NAME)

def add_expense(date, category, expense_name, amount):
    wb = load_workbook(FILE_NAME)
    ws = wb.active

    ws.append([date, category, expense_name, amount])

    wb.save(FILE_NAME)

def get_expenses():
    wb = load_workbook(FILE_NAME)
    ws = wb.active

    expenses = []

    for idx, row in enumerate(ws.iter_rows(min_row=2, values_only=True), start=2):
        expenses.append({
            "row": idx,
            "date": row[0],
            "category": row[1],
            "expense_name": row[2],
            "amount": row[3]
        })

    return expenses

def delete_expense(row_number):
    wb = load_workbook(FILE_NAME)
    ws = wb.active

    ws.delete_rows(row_number)

    wb.save(FILE_NAME)

def total_expense():
    wb = load_workbook(FILE_NAME)
    ws = wb.active

    total = 0

    for row in ws.iter_rows(min_row=2, values_only=True):
        total += float(row[3])

    return total

create_file()