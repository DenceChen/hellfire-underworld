import os

class Config:
    SECRET_KEY = os.environ.get('SECRET_KEY') or 'underworld-secret-key-2026'
    SQLALCHEMY_DATABASE_URI = 'sqlite:///underworld.db'
    SQLALCHEMY_TRACK_MODIFICATIONS = False
    BCRYPT_LOG_ROUNDS = 12
