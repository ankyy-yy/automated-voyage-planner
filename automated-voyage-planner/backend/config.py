import os
from dotenv import load_dotenv

# Load environment variables
load_dotenv()

class Config:
    """Configuration class for the application"""
    
    # Flask settings
    SECRET_KEY = os.environ.get('SECRET_KEY', 'your-secret-key-here')
    DEBUG = os.environ.get('DEBUG', 'False').lower() == 'true'
    PORT = int(os.environ.get('PORT', 5000))
    
    # Database settings
    DATABASE_URL = os.environ.get('DATABASE_URL', 'sqlite:///voyage_planner.db')
    
    # API Keys
    OPENAI_API_KEY = os.environ.get('OPENAI_API_KEY')
    WEATHER_API_KEY = os.environ.get('WEATHER_API_KEY')
    MARINE_TRAFFIC_API_KEY = os.environ.get('MARINE_TRAFFIC_API_KEY')
    
    # External API endpoints
    WEATHER_API_BASE_URL = os.environ.get('WEATHER_API_BASE_URL', 'https://api.openweathermap.org/data/2.5')
    MARINE_TRAFFIC_API_URL = os.environ.get('MARINE_TRAFFIC_API_URL', 'https://api.marinetraffic.com/api/v1')
    BUNKER_API_URL = os.environ.get('BUNKER_API_URL', 'https://api.bunkerindex.com')
    
    # AI Model settings
    OPENAI_MODEL = os.environ.get('OPENAI_MODEL', 'gpt-3.5-turbo')
    MAX_TOKENS = int(os.environ.get('MAX_TOKENS', 1000))
    TEMPERATURE = float(os.environ.get('TEMPERATURE', 0.7))
    
    # Weather settings
    WEATHER_FORECAST_DAYS = int(os.environ.get('WEATHER_FORECAST_DAYS', 7))
    
    # Route optimization settings
    MAX_ROUTE_POINTS = int(os.environ.get('MAX_ROUTE_POINTS', 100))
    OPTIMIZATION_TIMEOUT = int(os.environ.get('OPTIMIZATION_TIMEOUT', 30))
    
    # CORS settings
    CORS_ORIGINS = os.environ.get('CORS_ORIGINS', '*').split(',')
    
    # Logging settings
    LOG_LEVEL = os.environ.get('LOG_LEVEL', 'INFO')
    LOG_FILE = os.environ.get('LOG_FILE', 'voyage_planner.log')
    
    # Cache settings
    CACHE_TIMEOUT = int(os.environ.get('CACHE_TIMEOUT', 3600))  # 1 hour
    
    # File upload settings
    MAX_CONTENT_LENGTH = int(os.environ.get('MAX_CONTENT_LENGTH', 16 * 1024 * 1024))  # 16MB
    UPLOAD_FOLDER = os.environ.get('UPLOAD_FOLDER', 'uploads')
    
    @staticmethod
    def validate_config():
        """Validate that all required configuration is present"""
        required_vars = [
            'OPENAI_API_KEY',
            'WEATHER_API_KEY'
        ]
        
        missing_vars = []
        for var in required_vars:
            if not getattr(Config, var):
                missing_vars.append(var)
        
        if missing_vars:
            raise ValueError(f"Missing required environment variables: {', '.join(missing_vars)}")
        
        return True

# Development configuration
class DevelopmentConfig(Config):
    DEBUG = True
    LOG_LEVEL = 'DEBUG'

# Production configuration
class ProductionConfig(Config):
    DEBUG = False
    LOG_LEVEL = 'WARNING'

# Testing configuration
class TestingConfig(Config):
    TESTING = True
    DEBUG = True
    DATABASE_URL = 'sqlite:///:memory:'

# Configuration dictionary
config = {
    'development': DevelopmentConfig,
    'production': ProductionConfig,
    'testing': TestingConfig,
    'default': DevelopmentConfig
} 