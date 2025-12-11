from flask import Flask
from flask_cors import CORS
from dotenv import load_dotenv
import os

load_dotenv()

def create_app():
    app = Flask(__name__)
    CORS(app)

    # Register blueprints
    from app.routes import main
    app.register_blueprint(main.bp)

    return app
