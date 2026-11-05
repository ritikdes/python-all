from datetime import date
from flask import Flask
from flask_sqlalchemy import SQLAlchemy
from sqlalchemy import func

app = Flask(__name__)
app.config["SQLALCHEMY_DATABASE_URI"] = "sqlite:///expenses.db"
db = SQLAlchemy(app)

class Expense(db.Model):
    id = db.Column(db.Integer, primary_key=True)
    amount = db.Column(db.Float, nullable=False)
    category = db.Column(db.String(30), nullable=False)
    description = db.Column(db.String(200))
    date = db.Column(db.Date, default=date.today)

    def __repr__(self):
        return f"<Expense {self.id}: {self.category} - {self.amount}>"

with app.app_context():
    db.create_all()

    # e1 = Expense(amount=500, category="Food", description="Eating momo at jhamsikhel be like")
    # db.session.add(e1)

    # e2 = Expense(amount=100, category="Transportation", description="Bus fare")
    # db.session.add(e2)

    # e3 = Expense(amount=375, category="Others", description="Gifts for myself")
    # db.session.add(e3)

    # db.session.commit()
    # db.session.close()

    # print(Expense.query.all())

    # prints all expenses, newest first
    # print(Expense.query.order_by(Expense.date.desc()).all())

    # # print only one category
    # print(Expense.query.filter_by(category = "Food").all())

    # # print totals and per-category totals
    # total = db.session.query(func.sum(Expense.amount)).scalar()
    # per_category = (
    #     db.session.query(Expense.category, func.sum(Expense.amount))
    #     .group_by(Expense.category)
    #     .all()
    # )
    # print(f"Total amount: {total}")
    # print(per_category)