from . import employeeService
from app.employee.model import Employee, EmployeeSchema
from flask import Response, request, jsonify
from app import db
import bcrypt
from flask_jwt_extended import jwt_required


@employeeService.route('/')
def index():
    return "<h1>HELLO WORLD</h1>"

 
@employeeService.route('/list', methods=['GET'])
@jwt_required(locations=["headers"])
def list(): 
    itr = Employee.query.filter_by(status=1) 
    data = EmployeeSchema(many=True).dumps(itr)
    return data


@employeeService.route('/create', methods=['POST'])
@jwt_required(locations=["headers"])
def create(): 
    try:
        payload=request.json
        employee=Employee(**payload) 
        db.session.add(employee)
        employee.status=1
        pw_hash = bcrypt.hashpw(employee.password.encode('utf-8'), bcrypt.gensalt()).decode('utf-8')
        employee.password=pw_hash
        db.session.commit()
        resp=Response("Sucess!!!!", status=200)

        return jsonify({"message": "Success!"}), 200
    except Exception as e:
        print(e)
        resp=Response("Error", status=400)    ##check http status codes
        return jsonify({"message": "Error, Unsuccessfull"}), 400

@employeeService.route('/list/<employeeid>', methods=['GET'])
@jwt_required(locations=["headers"])
def list_by_id(employeeid):
    employee =Employee.query.get(employeeid)
    data = EmployeeSchema().dumps(employee)
    return data

# @employeeService.route('/list/<employeeid>', methods=['GET'])
# @jwt_required(locations=["headers"])
# def list_by_id(employeeid): 
#     # task = Tasks.query.filter_by(id=taskid) 
#     task =Tasks.query.get(taskid)
#     data = TasksSchema().dumps(task)
#    return data


@employeeService.route('/update', methods=['PUT'])
@jwt_required(locations=["headers"])
def update():
    try:
        payload=request.json
        employee=Employee(**payload) 
        db.session.merge(employee)
        employee.status=1
        db.session.commit()
        return jsonify({"message": "Success!"}), 200
    except Exception as e:
        print(e)
        resp=Response("Error", status=400) 
        return resp


@employeeService.route('/delete', methods=['DELETE'])
@jwt_required(locations=["headers"])
def delete(): 
    try:
        payload=request.json
        employee=Employee.query.get(payload["id"]) ## targetted change EVAL  
        employee.status=0 
        db.session.merge(employee) ## EVAL
        db.session.commit()
        return jsonify({"message": "Success!"}), 200
    except Exception as e:
        print(e)
        return jsonify({"message": "Error, Unsuccessfull"}), 200
    

