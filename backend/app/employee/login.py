from . import employeeService
from app.employee.model import Employee, EmployeeSchema
from flask import Response, request, Blueprint, jsonify
from flask_jwt_extended import create_access_token
from app import db
import bcrypt


@employeeService.route('/login', methods    =['POST','GET'])
def login():
    payload=request.json
    employee=Employee.query.filter_by(email=payload["email"]).first() ## targetted change EVAL 
    # print(employee.password)
    if employee != None  :
        if bcrypt.checkpw(payload["password"].encode('utf-8'), employee.password.encode('utf-8')):
            # print("Employee authenticated successfully")
            access_token = create_access_token(identity={'id': employee.id, 'name': employee.name, 'position': employee.position})
            return {"access_token": access_token, "position": employee.position}
        else:
            # print("Incorrect password")
            return jsonify({"status_code": 401,"msg": "Incorrect password"}), 401
    else : 
        # print("employee does not exist")
        return jsonify({"status_code": 401,"msg": "employee does not exist"}), 401

# https://youtu.be/9MHYHgh4jYc?si=c8iyoiH13f41crTb 

# check validity of username
# fetch username password and compare with inputted password (in hash form)
# if valid, user has been authenticated 