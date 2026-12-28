from flask import Flask


def create_app(test_config=None):
    app = Flask(__name__)

    app.config["TESTING"] = False

    if test_config:
        app.config.update(test_config)

    if app.config["TESTING"]:
        import os
        os.environ["TESTING"] = "true"

    from app.routes.api import api_bp
    from app.routes.web import web_bp

    app.register_blueprint(api_bp, url_prefix="/api")
    app.register_blueprint(web_bp)

    return app
