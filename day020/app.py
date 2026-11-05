from flask import Flask, render_template, request, redirect, url_for, flash
from flask_sqlalchemy import SQLAlchemy

app = Flask(__name__)
app.secret_key = "dev-secret-key"
app.config["SQLALCHEMY_DATABASE_URI"] = "sqlite:///contacts.db"
db = SQLAlchemy(app)

class Contact(db.Model):
    id = db.Column(db.Integer, primary_key=True)
    name = db.Column(db.String(100), nullable=False)
    phone = db.Column(db.String(10))
    email = db.Column(db.String(120))

@app.route("/", methods=["GET"])
def index():
    search_query = request.args.get("q", "")
    if search_query:
        contacts = Contact.query.filter(Contact.name.like(f"%{search_query}%")).all()
    else:
        contacts =  Contact.query.all()

    return render_template("index.html", contacts=contacts, search_query=search_query)
        

@app.route("/add", methods=["GET","POST"])
def add_contact():
    if request.method == "POST":
        name = request.form.get("name", "").strip()
        if not name:
            flash("Name is required", "error")
            return redirect(url_for("add_contact"))
        
        phone = request.form.get("phone","").strip()
        if len(phone) != 10 or not phone.isdigit():
            flash("Invalid number!", "error")
            return redirect(url_for("add_contact"))
        
        email = request.form.get("email","").strip()
        if "@" not in email or "." not in email:
            flash("Invalid email", "error")
            return redirect(url_for("add_contact"))

        new_contact = Contact(name=name, phone=phone, email=email)
        db.session.add(new_contact)
        db.session.commit()
        return redirect(url_for("index"))
    
    return render_template("add.html")

@app.route("/delete/<int:contact_id>", methods=["POST"])
def delete_contact(contact_id):
    contact = db.session.get(Contact, contact_id)
    if contact is not None:
        db.session.delete(contact)
        db.session.commit()
    return redirect(url_for("index"))


if __name__ == "__main__":
    with app.app_context():
        db.create_all()
    app.run(debug=True)