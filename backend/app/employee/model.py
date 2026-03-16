from app import db
from app import ma
from datetime import datetime

class Employee(db.Model):
    __table_args__ = {"schema":"tasks"}
    id = db.Column(db.Integer, primary_key=True)
    name = db.Column(db.String(80), nullable=False)
    mobile = db.Column(db.String(20), nullable=False)
    email = db.Column(db.String(120), unique=True, nullable=False)
    city = db.Column(db.String(80), nullable=False)
    password=db.Column(db.String(120), unique=True, nullable=False)
    prev_password=db.Column(db.String(120), nullable=False)
    password_date=db.Column(db.DateTime, nullable=False, default=datetime.now)
    position=db.Column(db.String(80), nullable=False)
    work_location=db.Column(db.String(80), nullable=False)
    start_date=db.Column(db.DateTime, nullable=False, default=datetime.now)
    end_date=db.Column(db.DateTime, nullable=False, default=datetime.now)
    status = db.Column(db.Integer)
    entity_id = db.Column(db.BigInteger)
    user_create = db.Column(db.BigInteger, nullable=False)
    user_edit = db.Column(db.BigInteger)
    date_create = db.Column(db.DateTime, nullable=False, default=datetime.now)
    date_edit = db.Column(db.DateTime)


## from SQLALchemy data class to json 
class EmployeeSchema(ma.SQLAlchemyAutoSchema):
    class Meta:
        model = Employee ##converts DB to json // automapping // E= fine grain control-could be done manually - to protect passwords 
        exclude = ("password","prev_password", "password_date")