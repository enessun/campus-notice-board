import os

VERSION = "0.1.0"
HOST = os.environ.get("APP_HOST", "127.0.0.1")
PORT = int(os.environ.get("APP_PORT", "8080"))
OWNER = os.environ.get("APP_OWNER", "")
DB_PATH = os.environ.get("APP_DB_PATH", "data/notices.db")
