from flask_wtf import FlaskForm
from wtforms import PasswordField, StringField, SubmitField ,EmailField
from wtforms.validators import DataRequired, Email, Length

class LoginForm(FlaskForm):
    email = EmailField("Email", validators=[DataRequired(), Email()])
    password = PasswordField("password", validators=[DataRequired(), Length(min=6)])
    login = SubmitField("Login")