##
from . import clientService 
import simplejson
from app.client.model import Client, ClientSchema
from flask import Response, request, jsonify
from app import db
from flask_jwt_extended import jwt_required


@clientService.route('/')
def index():
    return "<h1>HELLO WORLD</h1>"


@clientService.route('/list', methods=['GET'])
@jwt_required(locations=["headers"])
def list(): 
    itr = Client.query.filter_by(status=1) 
    data = ClientSchema(many=True).dumps(itr)
    return data


@clientService.route('/create', methods=['POST'])
@jwt_required(locations=["headers"])
def create(): 
    try:
        payload=request.json
        client=Client(**payload) 
        db.session.add(client)
        client.status=1
        db.session.commit()
        resp=Response("Sucess!!!!", status=200)
        return jsonify({"message": "Success!"}), 200
    except Exception as e:
        print(e)
        resp=Response("Error", status=400)    ##check http status codes
        return resp


@clientService.route('/list/<clientid>', methods=['GET'])
@jwt_required(locations=["headers"])
def list_by_id(clientid): 
    client =Client.query.get(clientid)
    data = ClientSchema().dumps(client)
    return data

@clientService.route('/update', methods=['PUT'])
@jwt_required(locations=["headers"])
def update():
    try:
        payload=request.json
        client=Client(**payload) 
        db.session.merge(client)
        client.status=1
        db.session.commit()
        return jsonify({"message": "Success!"}), 200
    except Exception as e:
        print(e)
        resp=Response("Error", status=400) 
        return resp



@clientService.route('/delete', methods=['DELETE'])
@jwt_required(locations=["headers"])
def delete(): 
    try:
        payload=request.json
        client=Client.query.get(payload["id"]) ## targetted change EVAL  
        client.status=0 
        db.session.merge(client) ## EVAL
        db.session.commit()
        return jsonify({"message": "Success!"}), 200
    except Exception as e:
        print(e)
        return jsonify({"message": "Error, Unsuccessfull"}), 200


##########


# conditional fetch from database   
 

# @clientService.route('/delete', methods=['DELETE'])
# def delete(): 
#     return 

# @clientService.route('/list', methods=['GET'])
# def list(): 
#     return 



