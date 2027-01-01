import os
from dotenv import load_dotenv
load_dotenv()

DB_USER = os.getenv("ORACLE_USER")
DB_PASSWORD = os.getenv("ORACLE_PASSWORD")
DB_HOST = os.getenv("ORACLE_HOST")
DB_PORT = int(os.getenv("ORACLE_PORT"))
DB_SERVICE = os.getenv("ORACLE_SERVICE")