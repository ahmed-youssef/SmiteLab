#!/usr/local/bin/python3
from SmiteLab import SmiteLab
from flask import Flask

# Constants
DEV_ID = "3732"
AUTH_KEY = "01D63DA71C424238BFB34FA9A36C543C"
HOST = '192.168.0.16'
PORT = 8000

# Connect to Smite SVC
smite_lab = SmiteLab(DEV_ID, AUTH_KEY)
smite_lab.connect_to_svc()
smite_lab.update_dbs()

# Flask
flask_app = Flask(__name__)

@flask_app.route('/')
def welcome_page():
    return "Welcome to SmiteLab!"


@flask_app.route('/gods/')
def post_gods():
    return smite_lab.get_all_gods()


@flask_app.route('/gods/<int:god_id>/')
def post_god(god_id):
    return smite_lab.get_god(god_id)


flask_app.run(HOST, PORT, debug=True)

# TODO: Check for patch update.
