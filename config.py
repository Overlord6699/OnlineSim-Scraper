import os
import hashlib
import time
from dotenv import load_dotenv

# Загружаем переменные окружения из .env файла
load_dotenv()

class Config:
    BASE_URL = "https://onlinesim.io/api/rent"
    USER_ID = os.getenv("ONLINESIM_USER_ID", "6268587")
    API_KEY = os.getenv("ONLINESIM_API_KEY", "")

    @staticmethod
    def generate_signature(timestamp, api_key):
        signature_string = f"{timestamp}{api_key}"
        return hashlib.md5(signature_string.encode()).hexdigest()

    @staticmethod
    def get_current_timestamp():
        return int(time.time())
