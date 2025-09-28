from flask import Flask
from .extensions import db, login_manager
from .auth import auth_bp
from .products import products_bp
from .cart import cart_bp
from .admin import admin_bp
from config import DevelopmentConfig

def create_app(config_class=DevelopmentConfig):
    app = Flask(__name__)
    app.config.from_object(config_class)

    # Initialize extensions
    db.init_app(app)
    login_manager.init_app(app)

    # Register blueprints
    app.register_blueprint(auth_bp, url_prefix="/auth")
    app.register_blueprint(products_bp, url_prefix="/products")
    app.register_blueprint(cart_bp, url_prefix="/cart")
    app.register_blueprint(admin_bp, url_prefix="/admin")

    @app.route("/")
    def home():
        return "🏪 Welcome to Flask E-Commerce!"
    # @auth_bp.route("/login")
    # def login():
    #     return "Login Page"

    return app
