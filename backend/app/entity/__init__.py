from flask import Blueprint

entityService = Blueprint('entity',__name__)

from . import route
