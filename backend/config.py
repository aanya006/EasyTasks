## configuration for the program

import os


class Config:
    # General Configurations
    SECRET_KEY = os.environ.get('SECRET_KEY') or 'you-will-never-guess'
    ## scheme name not database name (only in postgres, not in mySQL)
    SQLALCHEMY_DATABASE_URI = 'postgresql+psycopg2://postgres:011315@127.0.0.1:5432/postgres'
    SQLALCHEMY_TRACK_MODIFICATIONS = False
    JWT_SECRET_KEY = "super-secret"
    JWT_TOKEN_LOCATION = ["headers"]
    JWT_COOKIE_SECURE = False
    JWT_ACCESS_TOKEN_EXPIRES= 14400

# For development environment
class DevelopmentConfig(Config):
    # Database Configuration
    SQLALCHEMY_DATABASE_URI = 'postgresql+psycopg2://postgres:011315@127.0.0.1:5432/postgres'
    DEBUG = True

# For production environment
class ProductionConfig(Config):
    DEBUG = False

# Mapping configurations to be used
config = {
    'development': DevelopmentConfig,
    'production': ProductionConfig,
    'default': DevelopmentConfig
}


