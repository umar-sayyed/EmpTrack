from flask import Flask,render_template,request,redirect,url_for
from model import *


def setup_app():
    app=Flask(__name__)
    app.config["SQLALCHEMY_DATABASE_URI"]="sqlite:///my.sqlite3"
    app.app_context().push()
    db.init_app(app)
    db.create_all()
    print("Database is Configured Succesfully")
    return app

app=setup_app()


# Display Details --> Home Page 
@app.route('/')
def main():
    data=Employee.query.all()
    return render_template('home.html',data=data)


# CRUD Operations

# 1) ADD/CREATE
@app.route('/add_employee' ,methods=["POST","GET"])
def add_employee():
    if request.method=="POST":
        name=request.form["emp_name"]
        age=request.form["emp_age"]
        salary=request.form["emp_salary"]

        e=Employee(name=name,salary=salary,age=age)
        db.session.add(e)
        db.session.commit()
        return redirect('/')

    return render_template("add_employee.html")

# 2) UPDATE
@app.route('/edit_employee/<int:id>',methods=['POST','GET'])
def edit_employee(id):
    emp=Employee.query.filter_by(id=id).first()
    if request.method=="POST":

        # fetching new details from html
        new_name=request.form['name']
        new_salary=request.form['salary']
        new_age=request.form['age']


        # updating the new details in database  
        emp.name=new_name
        emp.salary=new_salary
        emp.age=new_age

        # commiting changes in db
        db.session.commit() 

        return redirect('/')
    return render_template('edit_employee.html',id=emp.id,emp=emp)


# 3) DELETE
@app.route('/delete_employee/<int:id>')
def delete_employee(id):
    emp=Employee.query.filter_by(id=id).first()
    db.session.delete(emp)
    db.session.commit()

    return redirect('/')


# this is used to handle the error in production scle websites and also developers turen off the debug=True in production case

# Behind the scenes, developers would log the error here to investigate later
# Redirect the user to the home page safely

'''
@app.errorhandler(500)
def handle_internal_error(error):
    return redirect('/') 
'''


if __name__=="__main__":
    app.run(debug=True)
