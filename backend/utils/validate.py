from sqlalchemy.orm import Session
from models.user import User

def validate_username(db: Session, username):
    if len(username) <= 0:
        raise Exception("Username is a mandatory field.")
    
    if db.query(User).filter(User.username == username).count() != 0:
        raise Exception("Username already exists.")
    

def validation_email(db: Session, email):
    if db.query(User).filter(User.email == email).count() != 0:
        raise Exception("Email already exists.")

def validate_password(password):
    if len(password) < 4:
        raise Exception("Password must have atleast 4 characters.")

def validate_content(content):
    if len(content) <= 0:
        raise Exception("Empty posts are not allowed")
    
