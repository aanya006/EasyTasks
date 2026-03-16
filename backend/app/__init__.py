from flask import Flask
from flask_sqlalchemy import SQLAlchemy
from flask_marshmallow import Marshmallow
from flask_cors import CORS
from flask_jwt_extended import JWTManager



app = Flask(__name__)
CORS(app)
## picking up congfiguration - developement / production - currently fixed code, meant to be picked up from enviroment 
app.config.from_object('config.DevelopmentConfig')
db = SQLAlchemy(app) ##initialising DB connection 
ma = Marshmallow(app) ## initialising marshelling from SQLALchemy data class to json for sending over the web
jwt = JWTManager(app)


## database connection 


from app.client import clientService
from app.employee import employeeService
from app.entity import entityService
from app.tasks import tasksService


app.register_blueprint(clientService,url_prefix ='/client')
app.register_blueprint(employeeService,url_prefix ='/employee')
app.register_blueprint(entityService,url_prefix ='/entity')
app.register_blueprint(tasksService,url_prefix ='/tasks')


## object for routing used - blueprint, intial problem faced folder structure was not taken into account. To counter that, for larger application with multiple modules blueprint is a better structure than straightforward route and app.. . 
