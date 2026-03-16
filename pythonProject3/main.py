import flask
from flask import render_template, Flask
from flask import request
import pymysql

app = Flask(__name__)

@app.route("/",methods=["POST","GET"])
def login():
    return render_template("index.html")


app.run()