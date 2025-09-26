from flask import Flask, request, json
from flask_cors import CORS
from app.config import Config
import logging
import os
from flask_sqlalchemy import SQLAlchemy
from flask_bcrypt import Bcrypt
from flask_marshmallow import Marshmallow

db = SQLAlchemy()
bcrypt = Bcrypt()
ma = Marshmallow()


environments = {"LOCAL": "local", "STAGING": "staging", "PROD": "production"}



class App(Flask):
    def __init__(self, *args, **kwargs):
        super(App, self).__init__(*args, **kwargs)


def boot_app(config_class=Config):
    app = App(__name__)

    app.config.from_object(config_class)

    db.init_app(app)
    bcrypt.init_app(app)


    print("booting app")

    @app.before_request
    def before_req():
        print("before request")



    return app
