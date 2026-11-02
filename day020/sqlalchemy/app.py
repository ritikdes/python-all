from flask import Flask
from flask_sqlalchemy import SQLAlchemy

app = Flask(__name__)
app.config["SQLALCHEMY_DATABASE_URI"] = "sqlite:///contacts.db"

db = SQLAlchemy(app)

class Contact(db.Model):
    id = db.Column(db.Integer, primary_key=True)
    name = db.Column(db.String(100), nullable=False)
    phone = db.Column(db.String(10))
    email = db.Column(db.String(120))

    def __repr__(self):
        return f"<Contact {self.id}: {self.name}>"

def add_contact(name, phone, email):
    with app.app_context():
        c = Contact(name=name, phone=phone, email=email)
        db.session.add(c)
        db.session.commit()

def view_all():
    with app.app_context():
        return Contact.query.all()

def search_contact(name):
    with app.app_context():
        return Contact.query.filter(Contact.name.like(f"%{name}%")).all()

def delete_contact(contact_id):
    with app.app_context():
        contact = db.session.get(Contact, contact_id)
        if contact:
            db.session.delete(contact)
            db.session.commit()
            return True
        return False

if __name__ == "__main__":
    with app.app_context():
        db.create_all()

        # add_contact("Hari", "9111222333", "ha@gmail.com")
        # print(search_contact("Ra"))
        # delete_contact("2")

        print(view_all())