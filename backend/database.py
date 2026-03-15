# database.py
from sqlalchemy import create_engine
from sqlalchemy.orm import declarative_base #to create different models (tables)

DATABASE_URL = "sqlite:///./db.db"

# Engine = responsible for connecting to the database and executing SQL commands such as queries and transactions
engine = create_engine(DATABASE_URL)

Base = declarative_base()

from sqlalchemy.orm import Session, sessionmaker

SessionLocal = sessionmaker(autocommit=False, autoflush=False, bind=engine)

#session = Session() # You can now use `session` to interact with the database


# Adding a new user: 
# new_user = User(username="john", password="secret")
# session.add(new_user) // session.add_all([new_user1, new_user2])
# session.commit() - to change database

# Querying users:
# specific_user = session.query(User).all() 
# // .filter(User.username == "john").first() // .one_or_none()
# filter_by // where

# Querying in ascending/descending order:
# users_asc = session.query(User).order_by(User.username, User.password).all()
# users_desc = session.query(User).order_by(User.username.desc()).all()

# Querying with OR/AND/NOT conditions:
# from sqlalchemy import or_/and_/not_
# users = session.query(User).where(or_(User.username == "john", User.password == "secret")).all()

# Deleting a user:
# session.delete(specific_user)
# session.commit()