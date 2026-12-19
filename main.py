import os
import sys
from dotenv import load_dotenv

load_dotenv()
database_url = os.getenv("DATABASE_URL")
api_key = os.getenv("API_KEY")
debug_mode = os.getenv("DEBUG", "False")

# Checking
if not database_url:
    sys.exit("Error: DATABASE_URL is missing or empty. Set it in .env")
if not api_key:
    sys.exit("Error: API_KEY is missing or empty. Set it in .env")

# Confirmed -> Print 
print("DATABASE_URL loaded: True")
print("API_KEY loaded: True")
print("Debug mode:", debug_mode)

print ("This was a test for our 1st GIT repo")