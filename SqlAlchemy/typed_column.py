import os
from dotenv import load_dotenv
from sqlalchemy import create_engine, TypedColumn, Named, Table
load_dotenv()
DATABASE_URL = os.getenv("DATABASE_URL")
engine = create_engine(DATABASE_URL, echo=True)

metadata = MetaData()

class UserCols(TypedColumns):

    id: Named[int] = Column(primary_key=True)

    name: Named[str | None] = Column(String(30))

    fullname: Named[str | None]


# Create user_account table
typed_user_table = Table(
    "user_account",
    metadata,
    UserCols
)
