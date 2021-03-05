#!/usr/local/bin/python3
from SmiteLab import SmiteLab
from flask import Flask, jsonify

# Constants
DEV_ID = "3732"
AUTH_KEY = "01D63DA71C424238BFB34FA9A36C543C"
HOST = '192.168.0.16'
PORT = 8000

# Connect to Smite SVC
smite_lab = SmiteLab(DEV_ID, AUTH_KEY)
smite_lab.init_db()

# Flask
flask_app = Flask(__name__)

@flask_app.route('/')
def home():
    return "Welcome to SmiteLab!"


@flask_app.route('/gods/')
def post_gods():
    gods = smite_lab.god_db.get_all()
    return jsonify([god.to_dict() for god in gods])


@flask_app.route('/gods/<int:god_id>/')
def post_god(god_id):
    god = smite_lab.god_db.get(god_id)
    if god is None:
        return "Invalid God ID: %d" % god_id
    return god.to_dict()


flask_app.run(HOST, PORT, debug=True)

# TODO: Check for patch update.
