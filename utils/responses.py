from flask import jsonify


def ok(data=None, message="success", status=200):
    return jsonify({"message": message, "data": data}), status


def created(data=None, message="created"):
    return ok(data=data, message=message, status=201)
