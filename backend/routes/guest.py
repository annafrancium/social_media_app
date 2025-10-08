from fastapi import Depends, HTTPException, APIRouter, status
from sqlalchemy.orm import Session
from models import Post, Like, Comment, User
from config.database import get_db
from sqlalchemy import func
from structure.guestUser import GuestPostResponse


router = APIRouter()

@router.post("/guest", response_model= list[GuestPostResponse], status_code=status.HTTP_200_OK )
def guestuser(db: Session = Depends(get_db)):
    try:
        posts = (
        db.query(
            Post.post_id,
            Post.content,
            Post.user_id,
            User.username,
            func.count(func.distinct(Comment.comment_id)).label("comment_count"),
            func.count(func.distinct(Like.like_id)).label("like_count"),
        )
        .join(User, User.id == Post.user_id)
        .outerjoin(Comment, Comment.post_id == Post.post_id)
        .outerjoin(Like, Like.post_id == Post.post_id)
        .filter(Post.status == "accepted")
        .group_by(Post.post_id, Post.content, Post.user_id, User.username)
        .order_by(
            (func.count(func.distinct(Comment.comment_id)) + func.count(func.distinct(Like.like_id))).desc()
        )
        .limit(5)
        .all()
        )    

        if not posts:
            raise HTTPException(status_code=404, detail="No posts found.")
        
        response = []
        for post in posts:
            response.append(
                GuestPostResponse(
                    user_id=post.user_id,
                    username=post.username,
                    post_id=post.post_id,
                    content=post.content,
                    like_count=post.like_count,
                    comment_count=post.comment_count,

                )
            )
                   
        return response

    except Exception as e:
        raise HTTPException(status_code=400, detail=f"Unexpected error: {str(e)}")
    