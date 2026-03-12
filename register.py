from flask import Flask, render_template, redirect, url_for, flash , request , session
from form import RegisterForm
import form
from model.user import db, User
from login_form import LoginForm


app = Flask(__name__)
app.config["SECRET_KEY"] = "your_secret_key_here"
app.config["SQLALCHEMY_DATABASE_URI"] = "postgresql://postgres:krishna123@localhost:5432/flaskdb"

# Initialize database with app
db.init_app(app)

# Create tables
with app.app_context():
    db.create_all()


@app.route("/register", methods=["GET", "POST"])
def register():
    form = RegisterForm()
    if form.validate_on_submit():
        username =  form.username.data 
        email = form.email.data
        mobile = form.mobile.data
        password = form.password.data
        user = User(username=username, email=email, mobile=mobile)
        user.set_password(password)
        db.session.add(user)
        db.session.commit()

        return "registration successful"
    return render_template("register.html", form=form)

@app.route("/login", methods=["GET", "POST"])
def login(): 
    login_form  = LoginForm()
    if login_form.validate_on_submit():
        User_email = login_form.email.data
        user_password = login_form.password.data
        user_table = User.query.filter_by(email=User_email).first()
        if user_table and user_table.check_password(user_password):
            session["user_id"] = user_table.id
            return redirect(url_for("dashboard"))
        else:
            return "Invalid password"
    return render_template("login.html", login_form=login_form)

@app.route("/dashboard")
def dashboard():
    if "user_id" not in session:
        return redirect(url_for("login"))
    
    return render_template("dashboard.html")
if __name__ == "__main__":
    app.run(debug=True)
