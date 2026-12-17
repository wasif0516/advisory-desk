import os
from dotenv import load_dotenv
load_dotenv()
class Settings:
    ORIGINS = os.getenv("ORIGINS", "http://localhost:3000").split(",")
    DATABASE_URL = os.getenv("DATABASE_URL")
    SECRET_KEY = os.getenv("SECRET_KEY")
    ALGORITHM = os.getenv("ALGORITHM", "HS256")
    ACCESS_TOKEN_EXPIRE_MINUTES = os.getenv("ACCESS_TOKEN_EXPIRE_MINUTES")
    GEMINI_API_KEY=os.getenv("GEMINI_API_KEY")
settings = Settings()