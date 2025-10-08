from fastapi import Depends, HTTPException, status, Request
from jose import JWTError, jwt
from sqlalchemy.orm import Session
from config.database import get_db
from utils.getInfo import get_user_by_id
import os
from dotenv import load_dotenv
from config.redis import r
load_dotenv()
SECRET_KEY=os.getenv("SECRET_KEY") 
ALGORITHM=os.getenv("ALGORITHM")
from utils.extractFromToken import extract_payload

def get_current_user(request: Request, db: Session = Depends(get_db)):
    
   
    payload = extract_payload(request)
    id = str(payload.get("id")) 
    jti = payload.get("jti")
    if not id or not jti:
        raise HTTPException(status_code=401, detail="Invalid token")
    
    if r.get(f"blacklist_jti:{jti}"):
        raise HTTPException(status_code=401, detail="Token has been revoked")
    
    user = get_user_by_id(db, id)
    if user is None:
        raise HTTPException(status_code=status.HTTP_401_UNAUTHORIZED, detail="User not found")
    
    return user
