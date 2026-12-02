from flask_sqlalchemy import SQLAlchemy

db=SQLAlchemy()

class Employee(db.Model):
    __tablename__="employee"
    id=db.Column(db.Integer,primary_key=True)
    name=db.Column(db.String,nullable=False)
    salary=db.Column(db.Float,db.CheckConstraint('salary > 0'),nullable=True)
    age=db.Column(db.Integer,db.CheckConstraint('age > 0'))