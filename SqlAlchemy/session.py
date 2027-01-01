import os
from dotenv import load_dotenv
from sqlalchemy import create_engine, text
from sqlalchemy.orm import Session

load_dotenv()
DATABASE_URL = os.getenv("DATABASE_URL")
engine = create_engine(DATABASE_URL, echo=True)

stmt = text("SELECT age, weight FROM test1 where Age > :age")
stmt2 = text("UPDATE test1 SET weight = :weight WHERE age = :age")
with Session(engine) as session:
    # results = session.execute(stmt, {"age": 10})
    session.execute(stmt2, [{"weight": 60, "age": 26}, {"weight": 30, "age": 10}])
    results=session.execute(text("select * from test1"))
    for row in results:
        print(f"Age: {row.age}, Weight: {row.weight}\n")
    session.commit()
