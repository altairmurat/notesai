from sqlalchemy import Column, Integer, String, ForeignKey
from sqlalchemy.orm import relationship
from database import Base, engine

#class User(Base): #singular name for table
#    __tablename__ = "users" #plural name for table |||| so table name is users and it will have user in it
#    
#    id = Column(Integer, primary_key=True)
#    username = Column(String, unique=True, nullable=False)
#    password = Column(String, nullable=False)

class BaseModel(Base):
    __abstract__ = True
    __unmapped__ = True
    
    id = Column(Integer, primary_key=True)
    
class Note(BaseModel):
    __tablename__ = "notes"
    
    title = Column(String)
    content = Column(String)
    user_id = Column(ForeignKey("users.id")) #foreign key from users table called id
    
class User(BaseModel):
    __tablename__ = "users"
    
    email = Column(String)
    hashed_password = Column(String)
    notes = relationship(Note) #relationship to notes table AND user will have a LIST of notes