from flask import jsonify
from flask_smorest import Blueprint





auth = Blueprint("Auth", __name__, url_prefix='/api/auth', description= "Authentication Endpoint")


@auth.route("/")
def index():
    return jsonify({
        "ststus": "success",
        "message": "bluprint test is worked",
        "data": []
    })