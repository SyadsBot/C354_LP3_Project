import os
from flask import Flask, render_template
from extensions import db
from routes.home_routes import home_bp
from routes.student_routes import student_bp
from routes.module_routes import module_bp
from routes.attempt_routes import attempt_bp

def create_app():
    app = Flask(__name__)
    
    # Configure the SQLite database
    basedir = os.path.abspath(os.path.dirname(__file__))
    app.config['SQLALCHEMY_DATABASE_URI'] = 'sqlite:///' + os.path.join(basedir, 'student_module.db')
    app.config['SQLALCHEMY_TRACK_MODIFICATIONS'] = False
    app.config['SECRET_KEY'] = 'your_secret_key_here'  # Change this to a real secret key
    
    # Initialize the database with the app
    db.init_app(app)

    # Import and register blueprints
    
    app.register_blueprint(home_bp)
    app.register_blueprint(student_bp)
    app.register_blueprint(module_bp)
    app.register_blueprint(attempt_bp)

    return app

# This allows you to run the application directly
if __name__ == '__main__':
    app = create_app()
    app.run(debug=True)
