#!/usr/local/bin/python3
from SmiteLab import SmiteLab
from flask import Flask, jsonify, render_template
import json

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

default_navs = {"Gods": {"href": "/gods/", "classes": ""},
                "Items": {"href": "/gods_json/", "classes": ""},
                "Create Build": {"href": "/gods_json/", "classes": ""}}

@flask_app.route('/')
def home_page():
    return render_template("home.html", nav_links=default_navs)

@flask_app.route('/gods/')
def gods_page():
    gods = smite_lab.god_db.get_all()
    gods_json = "var gods = " + json.dumps([god.to_dict() for god in gods])
    navs = default_navs.copy()
    navs["Gods"] = {"href": "#", "classes": " active", "onclick": "displaySearch(event)"}
    return render_template("gods.html", nav_links=navs, gods=gods_json)

@flask_app.route('/gods_json/')
def post_gods():
    gods = smite_lab.god_db.get_all()
    return jsonify([god.to_dict() for god in gods])

@flask_app.route('/gods_json/<int:god_id>/')
def post_god(god_id):
    god = smite_lab.god_db.get(god_id)
    if god is None:
        return "Invalid God ID: %d" % god_id
    return god.to_dict()


flask_app.run(HOST, PORT, debug=True)

# TODO: Check for patch update.
