from fastapi import Depends, HTTPException, APIRouter, status
from sqlalchemy.orm import Session
from config.database import get_db
from structure. user import UserDetailsResponse, Register
from utils.validate import validate_username, validation_email, validate_password
from utils.hashing import Hasher
from models.user import User
from utils.currentUser import get_current_user
from utils.getInfo import get_all_posts_by_status, get_post_by_id
from structure.post import PostResponse
from utils.checkRole import admin_user_check

router = APIRouter(prefix="/admin")

@router.post("/register", response_model = UserDetailsResponse, status_code=status.HTTP_201_CREATED)
def register(user: Register, db: Session = Depends(get_db), curr_user = Depends(get_current_user)):
    try:
        admin_user_check(curr_user.role_id)
        validate_username(db, user.username)
        validation_email(db, user.email)
        validate_password(user.password)
        user.password = Hasher.get_hash_password(user.password)

        new_user = User(username = user.username,
                        email = user.email,
                        hashed_password = user.password,
                        role_id = 2
                        )
        db.add(new_user)
        db.commit()
        db.refresh(new_user)
        return new_user
        
    except Exception as e:
        db.rollback()
        raise HTTPException(status_code=400, detail=f"Unexpected error: {str(e)}")

@router.patch("/pending/{post_id}", response_model=PostResponse, status_code=status.HTTP_200_OK)
def reject_post(
    post_id: int,
    db: Session = Depends(get_db),
    curr_user = Depends(get_current_user)
):
    try:
        admin_user_check(curr_user.role_id)


        post = get_post_by_id(db, post_id)
        if not post:
            raise HTTPException(status_code=404, detail="Post not found")
        
        if post.status.value == "pending":
            raise HTTPException(status_code=400, detail="Post status is already in pending")      

        post.status = "pending"
        db.commit()
        db.refresh(post)
        return post
    except Exception as e:
        db.rollback()
        raise HTTPException(status_code=400, detail=f"Unexpected error: {str(e)}")

@router.patch("/accept/{post_id}", response_model=PostResponse, status_code=status.HTTP_200_OK)
def approve_post(
    post_id: int,
    db: Session = Depends(get_db),
    curr_user = Depends(get_current_user)
):
    try:
        admin_user_check(curr_user.role_id)
        post = get_post_by_id(db, post_id)

        if not post:
            raise HTTPException(status_code=404, detail="Post not found")
        
        if post.status.value == "accepted":
            raise HTTPException(status_code=400, detail="Post is already accepted") 


        post.status = "accepted"
        db.commit()
        db.refresh(post)
        return post

    except Exception as e:
        db.rollback()
        raise HTTPException(status_code=400, detail=f"Unexpected error: {str(e)}")


@router.patch("/reject/{post_id}", response_model=PostResponse, status_code = status.HTTP_200_OK)
def reject_post(
    post_id: int,
    db: Session = Depends(get_db),
    curr_user = Depends(get_current_user)
):
    try:
        admin_user_check(curr_user.role_id)


        post = get_post_by_id(db, post_id)
        if not post:
            raise HTTPException(status_code=404, detail="Post not found")
        
        if post.status.value == "rejected":
            raise HTTPException(status_code=400, detail="Post is already rejected") 

        post.status = "rejected"
        db.commit()
        db.refresh(post)
        return post
    except Exception as e:
        db.rollback()
        raise HTTPException(status_code=400, detail=f"Unexpected error: {str(e)}")
    
    
 

@router.get("/list-pending-posts", response_model=list[PostResponse])
def get_pending_posts(
    db: Session = Depends(get_db),
    curr_user = Depends(get_current_user)
):

    try:
        admin_user_check(curr_user.role_id)

        posts = get_all_posts_by_status(db,"pending")
        if not posts:
            raise HTTPException(status_code=200, detail="No posts in the pending list")
        
        return posts
    except Exception as e:
        raise HTTPException(status_code=200, detail=f"{str(e)}")


@router.get("/list-accepted-posts", response_model=list[PostResponse])
def get_accepted_posts(
    db: Session = Depends(get_db),
    curr_user = Depends(get_current_user)
):

    try:
        admin_user_check(curr_user.role_id)

        posts = get_all_posts_by_status(db, "accepted")
        if not posts:
            raise HTTPException(status_code=200, detail="No posts in the accepted list")
        
        return posts
    except Exception as e:
        raise HTTPException(status_code=200, detail=f"{str(e)}")

@router.get("/list-rejected-posts", response_model=list[PostResponse])
def get_rejected_posts(
    db: Session = Depends(get_db),
    curr_user = Depends(get_current_user)
):

    try:
        admin_user_check(curr_user.role_id)

        posts = get_all_posts_by_status(db, "rejected")
        if not posts:
            raise HTTPException(status_code=200, detail="No posts in the rejected list")
        
        return posts
    except Exception as e:
        raise HTTPException(status_code=200, detail=f"{str(e)}")
