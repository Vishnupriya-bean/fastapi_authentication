from pydantic import BaseModel
class user_create(BaseModel):
    username:str
    password:str
    email:str
class user_out(BaseModel):
    id:int
    username:str
    email:str
    class Config:
        from_attributes=True 
        