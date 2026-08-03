import os
from dotenv import load_dotenv

# Base Directory (Project Root)
BASE_DIR = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))

# Load .env file from project root
dotenv_path = os.path.join(BASE_DIR, ".env")
load_dotenv(dotenv_path)

# API Keys
NEWS_API_KEY = os.getenv("NEWS_API_KEY", "")
RAPID_API_KEY = os.getenv("RAPID_API_KEY", "")

# Models Directory
MODELS_DIR = os.path.join(BASE_DIR, "models")
MODEL_FILE_PATH = os.path.join(MODELS_DIR, "stock_model.pkl")

# Ensure models directory exists
os.makedirs(MODELS_DIR, exist_ok=True)
