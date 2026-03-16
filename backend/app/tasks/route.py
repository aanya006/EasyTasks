from . import tasksService
import simplejson
from app.tasks.model import Tasks, TasksSchema
from flask import Response, request, jsonify
from app import db
from flask_jwt_extended import jwt_required
 

@tasksService.route('/')
def index():
    return "<h1>HELLO WORLD</h1>"

 
@tasksService.route('/list/<taskid>', methods=['GET'])
@jwt_required(locations=["headers"])
def list_by_id(taskid): 
    # task = Tasks.query.filter_by(id=taskid) 
    task =Tasks.query.get(taskid)
    data = TasksSchema().dumps(task)
    return data

@tasksService.route('/list', methods=['GET'])
@jwt_required(locations=["headers"])
def list(): 
    itr = Tasks.query.filter_by(status=1) 
    data = TasksSchema(many=True).dumps(itr)
    return data


@tasksService.route('/create', methods=['POST'])
@jwt_required(locations=["headers"])
def create(): 
    try:
        payload=request.json
        tasks=Tasks(**payload) 
        db.session.add(tasks)
        tasks.status=1
        db.session.commit()
        resp=Response("Sucess!!!!", status=200)
        return jsonify({"message": "Success!"}), 200
    except Exception as e:
        print(e)
        resp=Response("Error", status=400)    ##check http status codes
        return jsonify({"message": "Error, Unsuccessfull"}), 400


@tasksService.route('/update', methods=['PUT'])
@jwt_required(locations=["headers"])
def update():
    try:
        payload=request.json
        tasks=Tasks(**payload) 
        db.session.merge(tasks)
        tasks.status = 1
        db.session.commit()
        return jsonify({"message": "Success!"}), 200
    except Exception as e:
        print(e)
        resp=Response("Error", status=400) 
        return resp

@tasksService.route('/delete', methods=['DELETE'])
@jwt_required(locations=["headers"])
def delete(): 
    try:
        payload=request.json
        tasks=Tasks(**payload) 
        tasks.status=0
        db.session.merge(tasks) ## EVAL
        db.session.commit()
        return jsonify({"message": "Success!"}), 200
    except Exception as e:
        print(e)
        return jsonify({"message": "Error, Unsuccessfull"}), 400



