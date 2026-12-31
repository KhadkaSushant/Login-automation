import os
from dotenv import load_dotenv

# Load environment variables from .env file if present
load_dotenv()


class Config:
    BASE_URL = os.getenv("BASE_URL", "https://www.saucedemo.com/")
    
    STANDARD_USERNAME = os.getenv("STANDARD_USERNAME", "standard_user")
    STANDARD_PASSWORD = os.getenv("STANDARD_PASSWORD", "secret_sauce")
    LOCKED_OUT_USERNAME = os.getenv("LOCKED_OUT_USERNAME", "locked_out_user")
    INVALID_USERNAME = os.getenv("INVALID_USERNAME", "invalid_user")
    INVALID_PASSWORD = os.getenv("INVALID_PASSWORD", "wrong_password")
    
    BROWSER = os.getenv("BROWSER", "chrome").lower()
    HEADLESS = os.getenv("HEADLESS", "false").lower() == "true"
    EXPLICIT_WAIT = int(os.getenv("EXPLICIT_WAIT", "10"))
