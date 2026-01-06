from flask import Flask

from application.config import BaseConfig


def create_app(config_class=BaseConfig):
    flask_app = Flask(__name__, static_url_path="/static")
    flask_app.config.from_object(config_class)

    return flask_app
