from flask import Flask
import os

app = Flask(__name__)

# Set the ENV variable from the environment or default to 'development'
app.config['ENV'] = os.environ.get('FLASK_ENV', 'development')

# Select the appropriate configuration based on the environment
if app.config['ENV'] == 'production':
    app.config.from_object('config.ProductionConfig')
elif app.config['ENV'] == 'testing':
    app.config.from_object('config.TestingConfig')
else:
    app.config.from_object('config.DevelopmentConfig')

from app import views
