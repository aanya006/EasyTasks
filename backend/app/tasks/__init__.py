from flask import Blueprint

tasksService = Blueprint('tasks',__name__)

from . import route
