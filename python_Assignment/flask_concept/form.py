from flask_wtf import FlaskForm
from wtforms import StringField,SubmitField
from wtforms.validators import DataRequired,Length

 
class r_form(FlaskForm):  #creating class for form
    name=StringField("Name",validators=[DataRequired(),Length(max=50)])
    city=StringField("City",validators=[DataRequired(),Length(max=20)])
    phone=StringField("Phone Number",validators=[DataRequired(),Length(min=10)])
    submit=SubmitField("Register")