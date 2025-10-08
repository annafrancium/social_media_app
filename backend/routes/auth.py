from fastapi import Depends, HTTPException, APIRouter, status, Response, Request
from sqlalchemy.orm import Session
from structure.user import Register, UserDetailsResponse, Login
from models import User
from config.database import get_db
from utils.validate import validate_username, validation_email, validate_password
from utils.hashing import Hasher
from utils.getInfo import get_user_by_username
from utils.token import generate_token
from config.redis import r
import os
from dotenv import load_dotenv
from utils.extractFromToken import extract_payload
from datetime import datetime, timezone
load_dotenv()
ACCESS_TOKEN_EXPIRE_MINUTES = int(os.getenv("ACCESS_TOKEN_EXPIRE_MINUTES"))




router = APIRouter(prefix="/auth")

@router.post("/register", response_model = UserDetailsResponse, status_code=status.HTTP_201_CREATED)
def register(user: Register, db: Session = Depends(get_db)):
    try:
        validate_username(db, user.username)
        validation_email(db, user.email)
        validate_password(user.password)
        user.password = Hasher.get_hash_password(user.password)

        new_user = User(username = user.username,
                        email = user.email,
                        hashed_password = user.password,
                        role_id = 1
                        )
        db.add(new_user)
        db.commit()
        db.refresh(new_user)
        return new_user
        
    except Exception as e:
        db.rollback()
        raise HTTPException(status_code=400, detail=f"Unexpected error: {str(e)}")
    

@router.post("/login", response_model= UserDetailsResponse, status_code=status.HTTP_200_OK )
def login(res: Response, login_user: Login, db: Session = Depends(get_db)):
    try:
        user = get_user_by_username(db, login_user.username)
        if not user:
            raise Exception("Username not found. Try again.")
        encry_pass = Hasher.verify_password(login_user.password, user.hashed_password)
        if not encry_pass:
            raise Exception("Incorrect password. Try again.")
        token, jti = generate_token(user.id)
        r.setex(f"active_jti:{jti}", (ACCESS_TOKEN_EXPIRE_MINUTES)*60, user.id)

        res.headers['Authorization'] = f"Bearer {token}"

        return user
    
    except Exception as e:
        raise HTTPException(status_code=400, detail=f"Unexpected error: {str(e)}")



@router.post("/logout")
def logout(request: Request):
    
    payload = extract_payload(request)
    jti = payload.get("jti")
    exp = payload.get("exp")
    
    if not jti or not exp:
        raise HTTPException(status_code=401, detail="Invalid token")
    
    ttl = exp - int(datetime.now(timezone.utc).timestamp())
    r.setex(f"blacklist_jti:{jti}", ttl, "revoked")
    
    return {"message": "Logged out successfully"}
