import os
from dotenv import load_dotenv
from sqlalchemy import create_engine, URL, text

load_dotenv()

DATABASE_URL = URL.create(
    drivername="oracle+oracledb",
    username=os.getenv("ORACLE_USER"),
    password=os.getenv("ORACLE_PASSWORD"),
    host=os.getenv("ORACLE_HOST"),
    port=os.getenv("ORACLE_PORT"),
    query={"service_name": os.getenv("ORACLE_SERVICE")},
)
engine = create_engine(DATABASE_URL, echo=True)

with engine.connect() as connection:
    result = connection.execute(text("SELECT 1 from dual"))
    print("Oracle Database Connection Successful. Result:", result.scalar_one())

