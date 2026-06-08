from flask import Flask, render_template, request, redirect
from expense_tracker import (
    add_expense,
    get_expenses,
    delete_expense,
    total_expense
)

app = Flask(__name__)

@app.route('/')
def home():
    expenses = get_expenses()
    total = total_expense()

    return render_template(
        'index.html',
        expenses=expenses,
        total=total
    )

@app.route('/add', methods=['POST'])
def add():
    date = request.form['date']
    category = request.form['category']
    expense_name = request.form['expense_name']
    amount = float(request.form['amount'])

    add_expense(
        date,
        category,
        expense_name,
        amount
    )

    return redirect('/')

@app.route('/delete/<int:row>')
def delete(row):
    delete_expense(row)
    return redirect('/')

if __name__ == '__main__':
    app.run(debug=True)