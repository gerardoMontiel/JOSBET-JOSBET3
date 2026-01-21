from flask import Flask, render_template
from routes import auth_bp, main_bp, orders_bp


def create_app(env='development'):
    app = Flask(__name__)

    # Config básica
    app.config['DEBUG'] = env == 'development'
    app.config['SECRET_KEY'] = 'josbet123'

    # Rutas simples
    @app.route("/")
    def index():
        return render_template("index.html")

    @app.route("/carrito")
    def carrito():
        return render_template("carrito.html")

    @app.route("/registro")
    def registro():
        return render_template("registro.html")

    # Registrar blueprints
    app.register_blueprint(auth_bp)
    app.register_blueprint(main_bp)
    app.register_blueprint(orders_bp)

    return app
