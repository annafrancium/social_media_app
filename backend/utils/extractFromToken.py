from fastapi import Depends, HTTPException, status, Request
from jose import jwt, JWTError
import os
from dotenv import load_dotenv
from config.redis import r 

load_dotenv()
SECRET_KEY=os.getenv("SECRET_KEY") 
ALGORITHM=os.getenv("ALGORITHM")
 

def extract_payload(request: Request):
    try:
        request_header = request.headers.get("Authorization")
        if not request_header or not request_header.startswith("Bearer "):
            raise HTTPException(status_code=401, detail="Missing or invalid Authorization header")
        
        #[0]-header, [1]-payload, [2]-signature
        token = request_header.split(" ")[1]
        payload = jwt.decode(token, SECRET_KEY, algorithms=[ALGORITHM])

        return payload
    
    except JWTError:
        raise HTTPException(status_code=status.HTTP_401_UNAUTHORIZED, detail="Invalid token")
