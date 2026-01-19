from flask import Flask
from flask_jwt_extended import JWTManager
from flask_cors import CORS
from apscheduler.schedulers.background import BackgroundScheduler
import mysql.connector
from models import db
from routes.auth import auth_bp
from routes.user import user_bp
from routes.ads import ads_bp
from routes.admin import admin_bp
from middleware.rate_limiting import limiter
from middleware.logging import log_request_response

app = Flask(__name__)

# MySQL configuration
app.config['MYSQL_HOST'] = 'localhost'
app.config['MYSQL_USER'] = 'root'
app.config['MYSQL_PASSWORD'] = ''
app.config['MYSQL_DATABASE'] = 'dailywealth'

# JWT configuration
app.config['JWT_SECRET_KEY'] = 'your-secret-key'

# Enable CORS
CORS(app)

# Initialize db
db.init_app(app)

# Initialize JWT
jwt = JWTManager(app)

# Initialize rate limiter
limiter.init_app(app)

# Initialize logging
log_request_response(app)

# Register blueprints
app.register_blueprint(auth_bp, url_prefix='/auth')
app.register_blueprint(user_bp, url_prefix='/user')
app.register_blueprint(ads_bp, url_prefix='/ads')
app.register_blueprint(admin_bp, url_prefix='/admin')

# Initialize APScheduler
scheduler = BackgroundScheduler()
scheduler.start()

if __name__ == '__main__':
    app.run(debug=True)