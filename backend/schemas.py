from pydantic import BaseModel
    
class RegisterUserRequest(BaseModel):
    email: str
    password: str
    
class LoginUserRequest(BaseModel):
    email: str
    password: str
    
class Token(BaseModel):
    access_token: str
    token_type: str
    
class MakeNote(BaseModel):
    title: str
    content: str
    
class SearchNoteRequest(BaseModel):
    id: int