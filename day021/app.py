from flask import render_template, Flask, request, flash, redirect, url_for, Response
from models import db, app, Expense
from sqlalchemy import func
from datetime import datetime, date
import csv
import io
import math

CATEGORIES = ["Food", "Entertainment", "Utilities", "Shopping", "Transportation", "Others"]

# app = Flask(__name__)
# app.config["SQLALCHEMY_DATABASE_URI"] = "sqlite:///expenses.db"
app.secret_key = "dev-secret-key"

@app.route("/", methods=["GET"])
def index():
    expenses = Expense.query.order_by(Expense.date.desc()).all()
    total_amount = sum(e.amount for e in expenses)
    return render_template("index.html", expenses=expenses, total_amount=total_amount, categories=CATEGORIES)

@app.route("/add", methods=["GET", "POST"])
def add_expense():
    if request.method == "POST":
        amount_str = request.form.get("amount", "").strip()
        category_str = request.form.get("category", "").strip()
        description_str = request.form.get("description", "").strip()
        date_str = request.form.get("date", "").strip()

        has_error = False

        if category_str not in CATEGORIES:
            flash("invalid category", "danger")
            has_error = True

        try:
            amount = float(amount_str)
            if not math.isfinite(amount) or amount <= 0:
                raise ValueError("Invalid amount")
        except (TypeError, ValueError):
            flash("Enter valid number", "danger")
            has_error = True

        if not date_str:
            expense_date = date.today()
        else:
            try:
                expense_date = datetime.strptime(date_str, "%Y-%m-%d").date()
            except ValueError:
                flash("Invalid date format", "danger")
                has_error = True

        if not has_error:
            new_expense = Expense(amount=amount, category=category_str, description=description_str, date=expense_date)
            db.session.add(new_expense)
            flash("Expense added successfully", "success")
            db.session.commit()
            return redirect(url_for("index"))

    return render_template("add.html", categories=CATEGORIES, today=date.today().isoformat())       

@app.route("/delete/<int:expense_id>", methods=["POST"])
def delete_expense(expense_id):
    expense = db.get_or_404(Expense, expense_id)

    db.session.delete(expense)
    flash("Deleted successfully!", "success")
    db.session.commit()
    return redirect(url_for("index"))

@app.route("/edit/<int:expense_id>", methods=["GET", "POST"])
def edit_expense(expense_id):
    expense = db.get_or_404(Expense, expense_id)

    if request.method == "GET":
        return render_template("edit.html", expense=expense, categories=CATEGORIES)

    if request.method == "POST":
        amount_str = request.form.get("amount", "").strip()
        category = request.form.get("category", "").strip()
        description = request.form.get("description", "").strip()
        date_str = request.form.get("date", "").strip()

        has_error = False

        try:
            amount = float(amount_str)
            if not math.isfinite(amount) or amount <= 0:
                raise ValueError("Invalid amount")
        except (TypeError, ValueError):
            flash("Enter valid number", "danger")
            has_error = True

        if not date_str:
            expense_date = date.today()
        else:
            try:
                expense_date = datetime.strptime(date_str, "%Y-%m-%d").date()
            except ValueError:
                flash("Invalid date", "danger")
                has_error = True

        if category not in CATEGORIES:
            flash("Invalid category", "danger")
            has_error = True

        if not has_error:
            expense.amount = amount
            expense.category = category
            expense.description = description
            expense.date = expense_date
            db.session.commit()
            flash("Edit successful", "success")
            return redirect(url_for("index"))
        
        return render_template("edit.html", expense=expense, categories=CATEGORIES)

@app.route("/summary", methods=["GET"])
def summary():
    total = db.session.query(func.sum(Expense.amount)).scalar() or 0.0
    highest = Expense.query.order_by(Expense.amount.desc()).first()
    breakdown_query = db.session.query(Expense.category, func.sum(Expense.amount)).group_by(Expense.category).all()
    breakdown = {cat: amt for cat, amt in breakdown_query}

    return render_template("summary.html",total=total, highest=highest, breakdown=breakdown)

@app.route("/filter", methods=["GET"])
def filter_by_date():
    start_date = request.args.get("start_date")
    end_date = request.args.get("end_date")
    filtered_expenses = []

    if start_date and end_date:
        try:
            s_date = datetime.strptime(start_date, "%Y-%m-%d").date()
            e_date = datetime.strptime(end_date, "%Y-%m-%d").date()

            if s_date > e_date:
                flash("Start date cannot be later than end date.", "danger")
                return render_template("filter.html", expenses=[])

            filtered_expenses = Expense.query.filter(
                Expense.date >= s_date,
                Expense.date <= e_date
            ).order_by(Expense.date.desc()).all()
        except ValueError:
            flash("Invalid date format", "danger")
    return render_template("filter.html", expenses=filtered_expenses)

@app.route("/export")
def export_csv():
    expenses = Expense.query.order_by(Expense.date.desc()).all()

    output = io.StringIO()
    writer = csv.writer(output)

    writer.writerow(['Id', "Date", 'Category', 'Amount', 'Description'])

    for e in expenses:
        writer.writerow([e.id, e.date, e.category, e.amount, e.description])

    output.seek(0)

    return Response(
        output.getvalue(),
        mimetype="text/csv",
        headers={"Content-Disposition": "attachment;filename=expenses.csv"}
    )

if __name__ == "__main__":
    app.run(debug=True)