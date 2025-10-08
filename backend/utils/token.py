from jose import jwt
from datetime import datetime, timedelta
import os
from dotenv import load_dotenv
import uuid
load_dotenv
SECRET_KEY = os.getenv("SECRET_KEY")
ALGORITHM = os.getenv("ALGORITHM")
ACCESS_TOKEN_EXPIRE_MINUTES = os.getenv("ACCESS_TOKEN_EXPIRE_MINUTES")

def generate_token(user_id):
    jti = str(uuid.uuid4())
    expire = datetime.now() + timedelta(minutes=int(ACCESS_TOKEN_EXPIRE_MINUTES))
    # to_encode.update({"expires_at" : expire}) ->     "detail": "Unexpected error: Object of type datetime is not JSON serializable"
    payload = {
        "id": user_id,
        "exp": expire,
        "jti": jti
    }

    token = jwt.encode(payload, SECRET_KEY, ALGORITHM)

    print(token, "in func")
    print(jti)
    return token, jti
