from app import db
from app import ma
from datetime import datetime

class Tasks(db.Model):
    __table_args__ = {"schema":"tasks"}
    id = db.Column(db.Integer, primary_key=True)
    emp_id = db.Column(db.Integer) #check
    client_id= db.Column(db.Integer)
    task_name = db.Column(db.String(80), nullable=False)
    task_status = db.Column(db.Integer)
    status=db.Column(db.Integer) ## why is status there twice 
    date_assigned=db.Column(db.DateTime, nullable=False, default=datetime.now)
    date_due=db.Column(db.DateTime, nullable=False, default=datetime.now)
    date_end=db.Column(db.DateTime, nullable=False, default=datetime.now)
    task_desc=db.Column(db.String(120), nullable=False)
    entity_id = db.Column(db.BigInteger)
    user_create = db.Column(db.BigInteger, nullable=False)
    user_edit = db.Column(db.BigInteger)
    progress = db.Column(db.BigInteger)

    # date_create = db.Column(db.DateTime, nullable=False, default=DateTime.utcnow)

## from SQLALchemy data class to json 
class TasksSchema(ma.SQLAlchemyAutoSchema):
    class Meta:
        model = Tasks ##converts DB to json // automapping // E= fine grain control-could be done manually - to protect passwords 