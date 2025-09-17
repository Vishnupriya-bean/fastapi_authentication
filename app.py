from fastapi import FastAPI,Depends,HTTPException
from sqlalchemy.orm import Session
import schemas,models,database,bcrypt,utils
from database import get_db,engine
from models import Base
from utils import create_access_token
from typing import Dict
from fastapi.security import OAuth2PasswordRequestForm
app=FastAPI()
Base.metadata.create_all(bind=engine)

def hash_password(password:str):
    hashed=bcrypt.hashpw(password.encode('utf-8'),bcrypt.gensalt())
    return hashed.decode('utf-8')

def verify_password(plane_password:str,hashed_password:str):
    return bcrypt.checkpw(plane_password.encode('utf-8'),hashed_password.encode('utf-8'))

@app.post("/register",response_model=schemas.user_out)
def register(user:schemas.user_create,db:Session=Depends(get_db)):
    existing_user=db.query(models.User).filter(models.User.email==user.email).first()
    if existing_user:
        raise HTTPException(status_code=400,detail="user already exists")
    hashed_pw=hash_password(user.password)
    new_user=models.User( 
        username=user.username,
        email=user.email,
        password=hashed_pw
    )
    db.add(new_user)
    db.commit()
    db.refresh(new_user)
    return new_user

@app.post("/login",response_model=Dict[str,str])
def login(form_data: OAuth2PasswordRequestForm = Depends(),db:Session=Depends(get_db)):
    existing_user=db.query(models.User).filter(models.User.email==form_data.email).first()
    if not existing_user:
        raise HTTPException(status_code=400,detail="Invalid credentials")
    if not verify_password(form_data.password,existing_user.password):
        raise HTTPException(status_code=400,detail="Invalid credentials")
    access_token=create_access_token({"sub":existing_user.email})
    return {"token":access_token,"token_type":"Bearer"}