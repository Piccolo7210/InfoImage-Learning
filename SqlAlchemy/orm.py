import os
from dotenv import load_dotenv
from sqlalchemy.orm import DeclarativeBase, Session, Mapped, mapped_column, relationship, aliased, selectinload, joinedload, contains_eager
from sqlalchemy import create_engine, String, ForeignKey, insert, select, bindparam, and_, or_, func, update, delete
from typing import Optional, List
load_dotenv()

DATABASE_URL = os.getenv("DATABASE_URL")
engine = create_engine(DATABASE_URL, echo=True)

class Base(DeclarativeBase):
    pass

"""
We can define the User and address classes as follows to avoid the N+1 problem 
when fetching users and their associated addresses.


class User(Base):
 .....
    addresses: Mapped[List["Address"]] = relationship(
        back_populates="user", lazy="raise_on_sql"
    )


class Address(Base):
    ......
    user: Mapped["User"] = relationship(back_populates="addresses", lazy="raise_on_sql")




This would raise an error if we try to access the addresses of a user 
without explicitly loading them first, which helps to avoid the N+1 problem by ensuring that we only load the addresses when we actually need them.

addresses: Mapped[List["Address"]] = relationship(
        back_populates="user", lazy="selectin"
    )
this would use a SELECT IN query to load the addresses for all users in a single query, 
which is more efficient than loading them one at a time.
"""

class User(Base):
    __tablename__ = "users"
    
    id: Mapped[int] = mapped_column(primary_key=True)
    name: Mapped[str] = mapped_column(String(50))
    fullname: Mapped[Optional[str]]

    addresses: Mapped[List["Address"]] = relationship(back_populates="user")
    def __repr__(self) -> str:
        return f"User(id={self.id!r}, name={self.name!r}, fullname={self.fullname!r})"
class Address(Base):
    __tablename__ = "address"
    
    id: Mapped[int] = mapped_column(primary_key=True)
    user_id: Mapped[int] = mapped_column(ForeignKey("users.id"), nullable=False)
    email_address: Mapped[str] = mapped_column(String(100), nullable=False)

    user: Mapped[User] = relationship(back_populates="addresses")
    
    def __repr__(self) -> str:
        return f"Address(id={self.id!r}, user_id={self.user_id!r}, email_address={self.email_address!r})"

Base.metadata.create_all(engine)

def insert_user(name: str, fullname: Optional[str] = None):
    statement = insert(User).values(name=name, fullname=fullname)
    # print(statement)
    # print("\n\n\n")
    # print(statement.compile().params)
    with Session(engine) as session:
        session.execute(statement)
        session.commit()

        print(f"Inserted user: {statement.compile().params}")

# insert_user("Raime", "Rubia Jallal Raimee")

def subquery_example():
    with Session(engine) as session:
        scalar_subquery = (select(User.id).where(User.name == bindparam("name"))
        .scalar_subquery()
        )
        session.execute(
            insert(Address).values(user_id=scalar_subquery),
            {"name": "Ibnul", "email_address": "Ibnul@gmail.com"},
        )
        session.commit()

# subquery_example()

def subquery_returning_example():
    with Session(engine) as session:
        scalar_subquery = (select(User.id).where(User.name == bindparam("name"))
        .scalar_subquery()
        )
        result = session.execute(
            insert(Address)
            .values(user_id=scalar_subquery)
            .returning(Address.id),
            {"name": "Mustakim", "email_address": "mustakim45@gmail.com"},
        )
        session.commit()
        print("\n\n\n\n")
        print(f"Inserted Address ID: {result.scalar_one()}")

# subquery_returning_example()

def insert_from_select():
    with Session(engine) as session:
        select_stmt = select(User.id,User.name + "@yahoo.com")
        stmt = insert(Address).from_select(["user_id", "email_address"], select_stmt).returning(Address.id)
        result = session.execute(stmt)
        session.commit()
        print(f"Inserted Address ID: {result.scalar_one()}")

# insert_from_select()

def fetch_with_scalars():
    with Session(engine) as session:
        #returns a list of User objects
        # stmt = select(User).where(User.name == "Mustakim")

        stmt = select(User.name, Address.email_address).where(User.id == Address.user_id).where(User.name == "Mustakim").order_by(Address.id) 
        
        #Scalars only returns the first column of the result set, which is useful when you only need a single value from each row. In this case, it will return User objects.
        # result = session.scalars(stmt)
        
        result = session.execute(stmt)
        print(f"Fetched User: {result.all()}")

# fetch_with_scalars()

def fetch_with_label():
    with Session(engine) as session:
        stmt = select(("Username: "+ User.name).label("username"))
        result = session.execute(stmt)
        for row in result:
            print(f"Fetched User: {row.username}")

# fetch_with_label()
def fetch_with_and_or():
    with Session(engine) as session:
        stmt = select(User).where(
            and_(
                or_(
                    User.name == "Mustakim",
                    User.fullname == "Mustakim Bin Mohsin"
                ),
                User.id > 0
            )
        )
        result = session.execute(stmt)
        for row in result:
            print(f"Fetched User: {row.User}")
# fetch_with_and_or()

def fetch_wtih_join():
    # stmt = select(User.name, Address.email_address).join_from(User,Address);
    # stmt = select (User.name, Address.email_address).join(Address)
    stmt = select (User.name, Address.email_address).select_from(User).join(Address, User.id == Address.user_id)
    # stmt = select (User.name, Address.email_address).select_from(User).join(Address)

    #full join, outer join
    """
    Both the Select.join() and Select.join_from() methods accept keyword arguments Select.join.isouter and Select.join.full which will render LEFT OUTER JOIN and FULL OUTER JOIN, respectively:
    print(select(user_table).join(address_table, isouter=True))
    print(select(user_table).join(address_table, full=True))


    Ascending / descending is available from the ColumnElement.asc() and ColumnElement.desc() modifiers, which are present from ORM-bound attributes as well:

    print(select(User).order_by(User.fullname.desc()))
    """

    with Session(engine) as session:
        result = session.execute(stmt)
        for row in result:
            print(f"Fetched User: {row.name}, Email: {row.email_address}")
# fetch_wtih_join() 

def fetch_count():
    stmt = select(func.count("*")).select_from(User)
    with Session(engine) as session:
        result = session.execute(stmt)
        print(f"Total Users: {result.scalar_one()}")
# fetch_count()

# with Session(engine) as conn:
#     result = conn.execute(
#         select(User.name, func.count(Address.id).label("count"))
#         .join(Address)
#         .group_by(User.name)
#         .having(func.count(Address.id) > 1)
#     )
#     print(result.all())


"""
Using Join_from
"""
"""
with Session(engine) as conn:
    user1 = aliased(User)
    user2 = aliased(User)
    stmt = select(user1.name, user2.name).join_from(user1, user2, user1.id >user2.id)
    result = conn.execute(stmt)
    print(result.all())
"""

def fetch_with_subquery():
    with Session(engine) as session:
        subq = select(func.count(Address.id). label("Count"), Address.user_id).group_by(Address.user_id).subquery()
        results = session.execute(select(User.name, subq.c.Count).join(subq, User.id == subq.c.user_id))
        for row in results:
            print(f"Fetched User: {row.name}, Address Count: {row.Count}")
# fetch_with_subquery()

def fetch_with_cte():
    with Session(engine)as session:
        cte = select(func.count(Address.id).label("Count"), Address.user_id).group_by(Address.user_id).cte()
        results = session.execute(select(User.name, cte.c.Count).join_from(User, cte))
        for row in results:
            print(f"Fetched User: {row.name}, Address Count: {row.Count}")

# fetch_with_cte()

def fetch_with_aliased_subq():
    subq = select(Address).where(~Address.email_address.like("%ya.com")).subquery()
    aliased_subq = aliased(Address, subq)
    stmt = select(User, aliased_subq).join(aliased_subq, User.id == aliased_subq.user_id).order_by(User.id)
    with Session(engine) as session:
        result = session.execute(stmt)
        for user, address in result:
            print(f"Fetched User: {user}, Address: {address}")

# fetch_with_aliased_subq()

"""
#select(User).from_statement(u) tells SQLAlchemy: "Run this exact UNION query, and convert every returned row into a User ORM object."
stmt1 = select(User).where(User.name == "Mustakim")
stmt2 = select(User).where(User.name == "Raime")
u = stmt1.union(stmt2)
with Session(engine) as session:
    result = session.execute(select(User).from_statement(u))
    for User in result:
        print(f"Fetched User: {User}")

"""



"""

-------------------UPDATE----------------DELETE----------------

"""

def update_fullname(user_id: int, new_fullname: str):
    with Session(engine) as session:
        stmt = update(User).where(User.id == user_id).values(fullname=new_fullname)
        # stmt = update(User).values(fullname="Username: " + User.name)
        session.execute(stmt)
        session.commit()
        result = session.execute(select(User).where(User.id == user_id)).scalars()
        for row in result:
            print(f"Updated User ID {row.id} with new fullname: {row.fullname}")

# update_fullname(1, "Mustakim Mohsin")



"""
DATA MANIPULATION WITH THE ORM (without using SQLAlchemy Core and expressing SQL statements directly) 
The ORM provides a higher-level abstraction for working with database records as Python objects. 
You can create, read, update, and delete records using the ORM's session and mapped classes.

"""
def orm_insert_user():
    with Session(engine) as session:
        G = User(name="Gupal", fullname="Rohanur Rohan")
        H = User(name="Hori", fullname="Sopnil Das")
        session.add(G)
        session.add(H)
        session.flush()
        session.commit()
# orm_insert_user()

def get_user_by_id(id:  int):
    with Session(engine) as session:
        user = session.get(User, id)
        print(f"Fetched User by ID {id}: {user}")
# get_user_by_id(1)

def delete_user_by_id(id: int):
    with Session(engine) as session:
        user = session.get(User, id)
        if user:
            session.delete(user)
            session.commit()
            print(f"Deleted User with ID {id}")
        else:
            print(f"No User found with ID {id}")
# delete_user_by_id(2) 

def insert_user_address():
    user = User(name = "Rodoshi", fullname = "Maria Islam")
    address1 = Address(email_address = "maria.islam@gmail.com", user = user)
    #user.addresses.append(address1)  # This line is optional since we already set the user in address1
    print(f"user: {user.name}, address1: {user.addresses}")

# insert_user_address()



"""
Selection Load to avoid N+1 problem
It works well when you want to fetch the Child collection of related objects for a set of parent objects 
in a single query, rather than issuing separate queries for each parent object.
"""

def fetch_users_with_addresses():
    with Session(engine) as session:
        users = session.scalars(select(User).options(selectinload(User.addresses))).all()
        print(f"Number of users fetched: {len(users)}")
        for user in users:
            print(f"User: {user.name}, Addresses: {[address.email_address for address in user.addresses]}")
# fetch_users_with_addresses()

"""
Joined Load to avoid N+1 problem
It works well when you want to fetch the Parent and Child objects in a single query using a JOIN,
When the fetching object has many to one relationship with parent object, joined load is more efficient than selectin load because it avoids the additional query for each parent object.

"""
def fetch_users_with_addresses_joined():
    with Session(engine) as session:
        Addresses = session.scalars(select(Address).options(joinedload(Address.user, innerjoin=True))).order_by(Address.id).all()
        print(f"Number of addresses fetched: {len(Addresses)}")
        for address in Addresses:
            print(f"Address: {address.email_address}, User: {address.user.name}")
# fetch_users_with_addresses_joined()
def fetch_users_with_addresses_contains_eager():
    with Session(engine) as session:
        stmt = select(Address).join(Address.user).options(contains_eager(Address.user)).order_by(Address.id)
        Addresses = session.scalars(stmt).all()
        print(f"Number of addresses fetched: {len(Addresses)}")
        for address in Addresses:
            print(f"Address: {address.email_address}, User: {address.user.name}")
# fetch_users_with_addresses_contains_eager()