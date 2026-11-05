from models import app, db, Expense
import json
from datetime import datetime

FILENAME = "expenses.json"

with open(FILENAME, "r") as f:
    data = json.load(f)

count=0
with app.app_context():
    for item in data:
        expense_date = datetime.strptime(item["date"], "%Y-%m-%d").date()
        existing = Expense.query.filter_by(
                amount=item["amount"],
                category=item["category"],
                description=item["description"],
                date=expense_date).first()

        if not existing:
            expense = Expense(
                amount=item["amount"],
                category=item["category"],
                description=item["description"],
                date=expense_date
            )
            db.session.add(expense)
            count += 1
        
    db.session.commit()
    print(f"Migrated {count} expenses to the database")