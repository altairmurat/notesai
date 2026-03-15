from models import User, Note
from schemas import MakeNote, SearchNoteRequest

from fastapi import FastAPI, status, Depends, HTTPException

#for jwt
import models
from database import engine, SessionLocal
from typing import Annotated
from sqlalchemy.orm import Session
import auth
from auth import get_current_user

app = FastAPI()
app.include_router(auth.router)

#Create path between frontend and backend
from fastapi.middleware.cors import CORSMiddleware
origins = [
    "http://localhost:5500", #frontend address
]
app.add_middleware(
    CORSMiddleware,
    allow_origins=origins,
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)


#create database and all tables in the database
models.Base.metadata.create_all(engine)

def get_db(): #dependency to get database session
    db = SessionLocal()
    try:
        yield db
    finally:
        db.close()
        
db_dependency = Annotated[Session, Depends(get_db)] #dependency injection for database session
user_dependency = Annotated[dict, Depends(get_current_user)] #dependency injection for current user

@app.get("/email-and-id", status_code=status.HTTP_200_OK)
async def user(user: user_dependency, db: db_dependency):
    if user is None:
        raise HTTPException(
            status_code=status.HTTP_401_UNAUTHORIZED,
            detail="Invalid authentication credentials"
        )
    return {"User": user}

@app.get("/notes", status_code=status.HTTP_200_OK)
async def get_notes_titles(user: user_dependency, db: db_dependency):
    if user is None:
        raise HTTPException(
            status_code=status.HTTP_401_UNAUTHORIZED,
            detail="Invalid authentication credentials"
        )
    titles_of_notes = db.query(Note).filter(Note.user_id == user['id']).all()
    return {"Notes": [note.title for note in titles_of_notes]}

@app.post("/add-note", status_code=status.HTTP_201_CREATED)
async def create_note(note: MakeNote, user: user_dependency, db: db_dependency):
    if user is None:
        raise HTTPException(
            status_code=status.HTTP_401_UNAUTHORIZED,
            detail="Invalid authentication credentials"
        )
    new_note = Note(title=note.title, content=note.content, user_id=user['id'])
    db.add(new_note)
    db.commit()
    return {"message": "Note created successfully"}

@app.post("/note", status_code=status.HTTP_200_OK)
async def get_note_by_id(noteid: SearchNoteRequest, user: user_dependency, db: db_dependency):
    if user is None:
        raise HTTPException(
            status_code=status.HTTP_401_UNAUTHORIZED,
            detail="Invalid authentication credentials"
        )
    note = db.query(Note).filter(Note.id == noteid.id, Note.user_id == user['id']).first()
    if note is None:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail="Note not found"
        )
    return {"content": note.content}

#creating users
#user1 = User(email="a@gmail.com", password="123")
#user2 = User(email="b@gmail.com", password="456")

#creating notes
#note1 = Note(content="This is note 1")
#note2 = Note(content="This is note 2")
#note3 = Note(content="This is note 3")

#associating notes with users
#user1.notes.extend([note1, note2])
#user2.notes.append(note3)

#adding users (and their notes) to the session
#session.add_all([user1, user2])
#session.commit()  #committing the changes to the database

#print(f"{user1.notes}")
#print(f"{user2.notes}")