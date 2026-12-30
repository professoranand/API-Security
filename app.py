import os
from dotenv import load_dotenv

load_dotenv()

print("Current folder:", os.getcwd())
print("ENV loaded:", load_dotenv())
print("API Key:", os.getenv("API_KEY"))