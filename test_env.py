import os
from dotenv import load_dotenv

load_dotenv()
print("SECRET_KEY =", os.getenv("SECRET_KEY"))



