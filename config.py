import os
from pathlib import Path

# Get the base directory (where this config file is located)
basedir = Path(__file__).parent.absolute()

class Config:
    SECRET_KEY = os.environ.get('SECRET_KEY') or 'dev-secret-key-change-in-production'
    
    # Use environment variable for database URL in production (PostgreSQL)
    # Fall back to SQLite for local development
    database_url = os.environ.get('DATABASE_URL')
    if database_url:
        # Handle PostgreSQL URL format (some platforms use postgres:// instead of postgresql://)
        if database_url.startswith('postgres://'):
            database_url = database_url.replace('postgres://', 'postgresql://', 1)
        SQLALCHEMY_DATABASE_URI = database_url
    else:
        # Local SQLite for development
        instance_path = basedir / 'instance'
        instance_path.mkdir(exist_ok=True)
        database_path = instance_path / 'database.db'
        # Convert to string with forward slashes for SQLite URI (Windows compatibility)
        database_uri = str(database_path).replace('\\', '/')
        SQLALCHEMY_DATABASE_URI = f'sqlite:///{database_uri}'
    
    SQLALCHEMY_TRACK_MODIFICATIONS = False

