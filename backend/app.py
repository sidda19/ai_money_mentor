# ============================================================
# app.py — Flask entry point for AI Money Mentor
# ============================================================

from flask import Flask
from flask_cors import CORS
from routes.planner_routes import planner_bp

def create_app():
    """Application factory pattern for clean initialization."""
    app = Flask(__name__)

    # Allow cross-origin requests from the React frontend (localhost:3000)
    CORS(app, resources={r"/api/*": {"origins": "*"}})

    # Register route blueprints
    app.register_blueprint(planner_bp, url_prefix="/api")

    @app.route("/")
    def health_check():
        return {"status": "AI Money Mentor backend is running ✅"}, 200

    return app


if __name__ == "__main__":
    app = create_app()
    # Debug mode ON for hackathon; turn off in production
    app.run(debug=True, host="0.0.0.0", port=5000)
