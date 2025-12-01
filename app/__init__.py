from flask import Flask

def create_app():
    """Create and configure Flask application.

    Returns:
        Flask: Configured Flask application instance
    """
    app = Flask(__name__)

    # Register blueprints
    from app import routes
    app.register_blueprint(routes.bp)

    return app
