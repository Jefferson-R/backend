import os
from flask import Flask
from sqlalchemy import text
from dotenv import load_dotenv
from flask_migrate import Migrate
from app.extensions import db, init_cloudinary
from app.models import Categoria, Marca, Equipo
from app.routes import categorias_bp

load_dotenv()

def create_app():
    app = Flask(__name__)
    app.config["CLOUDINARY_CLOUD_NAME"] = os.getenv("CLOUDINARY_CLOUD_NAME")
    app.config["CLOUDINARY_API_KEY"] = os.getenv("CLOUDINARY_API_KEY")
    app.config["CLOUDINARY_API_SECRET"] = os.getenv("CLOUDINARY_API_SECRET")

    init_cloudinary(app)    

    database_url = os.getenv("DATABASE_URL")
        

    if not database_url:
        raise RuntimeError("No se encontró DATABASE_URL")

    database_url = database_url.replace(
        "postgresql://",
        "postgresql+psycopg2://",
        1
    )

    app.config["SQLALCHEMY_DATABASE_URI"] = database_url
    app.config["SQLALCHEMY_TRACK_MODIFICATIONS"] = False

    db.init_app(app)
    migrate = Migrate(app, db)
    app.register_blueprint(categorias_bp)

    @app.route("/")
    def inicio():
        return {
            "mensaje": "API REST - Proyecto Modulo 2",
            "estado": "Funcionando correctamente"
        }

    @app.route("/probar-db")
    def probar_db():
        try:
            db.session.execute(text("SELECT 1"))
            return {"mensaje": "Conexión exitosa con Neon PostgreSQL"}
        except Exception as error:
            return {"mensaje": "Error de conexión", "detalle": str(error)}, 500

    return app