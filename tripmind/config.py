import os
from dotenv import load_dotenv

load_dotenv()

MOCK_API_URL: str = os.getenv("MOCK_API_URL", "https://mock-api.example/travel")
CACHE_PATH: str = os.getenv("CACHE_PATH", "tripmind_cache.db")
CACHE_TTL_SECONDS: int = int(os.getenv("CACHE_TTL_SECONDS", "86400"))
REQUEST_TIMEOUT_SECONDS: int = int(os.getenv("REQUEST_TIMEOUT_SECONDS", "10"))
MAX_RETRIES: int = int(os.getenv("MAX_RETRIES", "3"))
