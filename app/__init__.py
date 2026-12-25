import os
from pathlib import Path
from flask import Flask
from .db import init_app
from .routes import bp

def create_app(test_config=None):
    app = Flask(__name__, instance_relative_config=True)
    app.config.from_mapping(
        SECRET_KEY=os.environ.get("FLASK_SECRET_KEY", "local-development-key-change-before-deployment"),
        DATABASE=os.environ.get("DATABASE_PATH", str(Path(app.instance_path) / "tasks.sqlite")),
        MAX_CONTENT_LENGTH=1 * 1024 * 1024,
    )
    if test_config:
        app.config.update(test_config)
    Path(app.instance_path).mkdir(parents=True, exist_ok=True)
    init_app(app)
    app.register_blueprint(bp)
    return app
