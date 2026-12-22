import os

from dotenv import load_dotenv
from flask import Flask, render_template
from sqlalchemy import URL
from flask_sqlalchemy import SQLAlchemy
from flask_migrate import Migrate
from flask_wtf.csrf import CSRFProtect

db = SQLAlchemy()
migrate = Migrate()
csrf = CSRFProtect()


def create_app():
    load_dotenv()

    app = Flask(__name__)

    app.config["SECRET_KEY"] = os.getenv("SECRET_KEY")

    database_url = URL.create(
        drivername="postgresql+psycopg",
        username="ems_user",
        password=os.getenv("DB_PASSWORD"),
        host="localhost",
        port=5432,
        database="ems_db",
    )

    app.config["SQLALCHEMY_DATABASE_URI"] = database_url
    app.config["SQLALCHEMY_TRACK_MODIFICATIONS"] = False

    csrf.init_app(app)
    db.init_app(app)
    migrate.init_app(app, db)
    from app.models import Employee
    from app.employees import employees_bp
    app.register_blueprint(employees_bp)

    @app.route("/")
    def home():
        return render_template("dashboard.html")

    return app
