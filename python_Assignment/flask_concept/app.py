from flask import  Flask,render_template
from form import r_form

app = Flask(__name__)

app.config['SECRET_KEY']="2f5d16329077ba59d177a7ffe2b53f0b53910633a4d8861a0c5fdb1f527c61f3"

form_data={}

# Creating route for registration form
@app.route("/",methods=["GET","POST"])
def registration():
    f_data=r_form() # creating form object

    if f_data.validate_on_submit(): # Validating the data on submit and storing the values in variables
        Name= f_data.name.data
        City=f_data.city.data
        Phone=f_data.phone.data

        data={"city":City,"phone":Phone}
        form_data[Name]=data #Saving submitted data in dictionary
        print(form_data) # prints the dictionary data in terminal

        return render_template("confirm.html",n=Name,c=City,p=Phone, h=form_data) #app renders confirm.html after submittion
       
    return render_template("form.html",form=f_data) #app renders form.html before submittion
    
if __name__=="__main__":
    app.run(debug=True)