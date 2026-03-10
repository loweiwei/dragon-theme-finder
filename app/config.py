from pathlib import Path
from dotenv import load_dotenv
import os

load_dotenv()

BASE_DIR = Path(__file__).resolve().parent.parent

DATABASE_URL = os.getenv("DATABASE_URL", "sqlite:///data/themes.db")
IMAGE_BASE_DIR = os.getenv("IMAGE_BASE_DIR", "images")
