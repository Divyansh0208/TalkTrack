from flask import Flask
from flask_cors import CORS
from config import Config

from routes.health import health_bp
from routes.meetings import meetings_bp
from routes.summaries import summaries_bp
from routes.attendance import attendance_bp


def create_app():
    app = Flask(__name__)
    app.config.from_object(Config)

    # CORS (Frontend ↔ Backend)
    CORS(app, resources={r"/*": {"origins": "*"}})

    app.register_blueprint(health_bp)
    app.register_blueprint(meetings_bp, url_prefix="/meetings")
    app.register_blueprint(summaries_bp, url_prefix="/summaries")
    app.register_blueprint(attendance_bp, url_prefix="/attendance")

    return app


app = create_app()

if __name__ == "__main__":
    app.run(debug=True)
