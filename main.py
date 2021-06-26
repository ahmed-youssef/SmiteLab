#!/usr/local/bin/python3
from SmiteLab import SmiteLab
from flask import Flask, jsonify, render_template, request
import smtplib, ssl

# Constants
DEV_ID = "3732"
AUTH_KEY = "01D63DA71C424238BFB34FA9A36C543C"
HOST = '0.0.0.0'
PORT = 8000


smite_lab = SmiteLab(DEV_ID, AUTH_KEY)
smite_lab.init()

flask_app = Flask(__name__)


def get_navs(active=None):
    navs = {"Gods": {"href": "/gods/", "classes": ""},
            "Items": {"href": "/items/", "classes": ""},
            "Create Build": {"href": "/build/", "classes": ""}}
    if active:
        navs[active] = {"href": "#", "classes": " active", "onclick": "vm.displaySearch(event)"}
    return navs


@flask_app.route('/')
def home_page():
    return render_template("home.html",
                           nav_links=get_navs(),
                           entries=smite_lab.get_all_json(),
                           script='js/home.js')


@flask_app.route('/gods/')
def gods_page():
    return render_template("gods.html",
                           nav_links=get_navs("Gods"),
                           entries=smite_lab.god_db.get_json(),
                           script='js/gods.js')


@flask_app.route('/items/')
def items_page():
    return render_template("items.html",
                           nav_links=get_navs("Items"),
                           entries=smite_lab.item_db.get_json(),
                           script='js/items.js')


@flask_app.route('/build/')
def build_page():
    return render_template("build.html",
                           nav_links=get_navs("Create Build"),
                           entries=smite_lab.get_all_json(),
                           script='js/build.js')


@flask_app.route('/feedback/', methods=['GET', 'POST'])
def feedback_page():
    if request.method == 'POST':
        context = ssl.create_default_context()
        email = "smitecraftdev@gmail.com"
        input_email = request.form.get('inputEmail')
        with smtplib.SMTP_SSL("smtp.gmail.com", 465, context=context) as server:
            server.login(email, "$mitecraftonly1")
            message = """Subject: %s\n\nFrom: %s\nMessage:\n%s
            """%(request.form.get('inputSubject'), input_email, request.form.get('inputMessage'))
            server.sendmail(input_email, email, message)
    return render_template("feedback.html",
                           nav_links=get_navs())


@flask_app.route('/json/gods')
def post_gods():
    gods = smite_lab.god_db.get_all()
    return jsonify([god.to_dict() for god in gods])


if __name__ == "__main__":
    flask_app.run(HOST, PORT, debug=True)
