import os
from dotenv import load_dotenv

load_dotenv()

DATABASE_URL = os.getenv("DATABASE_URL")
SECRET_TOKEN = os.getenv("SECRET_TOKEN")

if not DATABASE_URL or not SECRET_TOKEN:
    raise RuntimeError("DATABASE_URL atau SECRET_TOKEN belum diisi di .env")

if __name__ == "__main__":
    print("Konfigurasi .env berhasil dibaca")