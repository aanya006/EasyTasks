from app import db
from app import ma
from datetime import datetime

class Client(db.Model):
    __table_args__ = {"schema":"tasks"}
    id = db.Column(db.Integer, primary_key=True)
    name = db.Column(db.String(80), nullable=False)
    mobile = db.Column(db.String(20), nullable=False)
    email = db.Column(db.String(120), unique=True, nullable=False)
    address = db.Column(db.String(200), nullable=False)
    city = db.Column(db.String(80), nullable=False)
    status = db.Column(db.Integer)
    entity_id = db.Column(db.BigInteger)
    user_create = db.Column(db.BigInteger)
    user_edit = db.Column(db.BigInteger)
    date_create = db.Column(db.DateTime, nullable=False, default=datetime.now)
    date_edit = db.Column(db.DateTime, default=datetime.now)


## validate presense of certain field which are not nullable and validate data types.  

## from SQLALchemy data class to json 
class ClientSchema(ma.SQLAlchemyAutoSchema):
    class Meta:
        model = Client ##converts DB to json // automapping // E= fine grain control-could be done manually - to protect passwords 