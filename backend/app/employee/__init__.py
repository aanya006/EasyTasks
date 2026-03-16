from flask import Blueprint

employeeService = Blueprint('employee',__name__)

from . import route
from . import login



