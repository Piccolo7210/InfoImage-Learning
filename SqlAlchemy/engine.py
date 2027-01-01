from sqlalchemy import create_engine,text
engine = create_engine(
	"postgresql+psycopg://postgres:[password]@localhost:5432/mydb", echo=True
)
#Create Table
with engine.connect() as connection:
	connection.execute(text("CREATE TABLE test1 (Age int, Weight int)"))
	connection.execute(text("INSERT into test1 (Age, Weight) VALUES (:Age, :Weight) "), [{"Age": 10, "Weight": 5}, {"Age": 26, "Weight": 50}],
	)
	connection.commit()
