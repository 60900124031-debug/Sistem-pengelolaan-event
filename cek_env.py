import os
from dotenv import load_dotenv

load_dotenv()
token = os.getenv("SECRET_TOKEN")
print("SECRET_TOKEN terbaca" if token else "SECRET_TOKEN belum diisi")