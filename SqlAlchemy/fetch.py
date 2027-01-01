from sqlalchemy import create_engine,text
import os
from dotenv import load_dotenv

load_dotenv()
DATABASE_URL = os.getenv("DATABASE_URL")
engine = create_engine(DATABASE_URL, echo=True)

with engine.begin() as connection:
    # results = connection.execute(text("SELECT * FROM test1"))
    results = connection.execute(text("SELECT age, weight FROM test1 where Age > :age"), {"age": 10})
    for row in results:  #Attribute name
        print(f"Age: {row.age}, Weight: {row.weight}\n")
    
    
    # for age, weight in results:   #Tuple access
    #     print(f"Age: {age}, Weight: {weight}\n")
 
    """  
      for row in results: #Index access
          Age = row[0]
          Weight = row[1]
          print(f"Age: {Age}, Weight: {Weight}\n")
    """
    
    """
     for row in results.mappings(): #Mapping access
         Age = row["age"]
         Weight = row["weight"]
         print(f"Age: {Age}, Weight: {Weight}\n")
    
    #Mapping access
    """

    