import os


os.environ.setdefault("DATABASE_URL", "sqlite:///test_shortener.db")
os.environ.setdefault("BASE_URL", "http://localhost:8000")