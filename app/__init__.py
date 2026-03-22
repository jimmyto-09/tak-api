import os
from flask import Flask
from app.db import db
from app.metrics import setup_metrics

def create_app(test_config=None):
    app = Flask(__name__)

    app.config["SQLALCHEMY_DATABASE_URI"] = os.getenv(
        "DATABASE_URL",
        "postgresql://postgres:1234@localhost:5432/task"
    )
    app.config["SQLALCHEMY_TRACK_MODIFICATIONS"] = False

    if test_config:
        app.config.update(test_config)

    db.init_app(app)

    from app.routes import bp
    app.register_blueprint(bp)

    setup_metrics(app)

    with app.app_context():
        db.create_all()

    return app
    