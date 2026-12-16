import os
import sys
from dotenv import load_dotenv

load_dotenv()
database_url = os.getenv("DATABASE_URL")
api_key = os.getenv("API_KEY")
debug_mode = os.getenv("DEBUG")

print ("API key:", api_key is not None)
print ("Debug mode:" , debug_mode)
print("Database_URL:", database_url is not None)
if not database_url:
    sys.exit("Error: DATABASE_URL is not set")
if not api_key:
    sys.exit("Error: API_KEY is not set")



print ("This was a test for our 1st GIT repo")