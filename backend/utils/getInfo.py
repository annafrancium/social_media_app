from sqlalchemy.orm import Session
from models.user import User
from models.post import Post
from models.comment import Comment
from models.like import Like


def get_user_by_username(db: Session, username):
    return db.query(User).filter(User.username == username).first()

def get_user_by_id(db: Session, id):
    return db.query(User).filter(User.id == id).first()



def get_post_by_id(db: Session, id):
    return db.query(Post).filter(Post.post_id == id).first() 

def get_post_by_id_status(db: Session, id, stat):
    return db.query(Post).filter(
            Post.user_id == id,
            Post.status == stat).all()

def get_post_by_post_id_status(db: Session, id, stat):
    return db.query(Post).filter(
            Post.post_id == id,
            Post.status == stat).all()

def get_all_posts_by_user_id(db: Session, user_id: int):
    return db.query(Post).filter(Post.user_id == user_id).all()

def get_all_posts_by_status(db:Session, status):
    return db.query(Post).filter(Post.status == status).all()

from models import Post, User

from sqlalchemy import func
from models import Post, User, Like, Comment

def get_all_posts(db):
    return (
        db.query(
            Post.post_id,
            Post.user_id,
            User.username,
            Post.content,
            Post.status,
            func.count(Like.post_id).label("like_count"),
            func.count(Comment.post_id).label("comment_count")
        )
        .join(User, User.id == Post.user_id)
        .outerjoin(Like, Like.post_id == Post.post_id)
        .outerjoin(Comment, Comment.post_id == Post.post_id)
        .filter(Post.status == "accepted")       # <- only accepted posts
        .group_by(Post.post_id, User.username)
        .all()
    )



def get_comment_by_comment_id(db: Session, id):
    return db.query(Comment).filter(Comment.comment_id == id).first() 

def get_all_comment_by_post_id(db: Session, id):
    return db.query(Comment).filter(Comment.post_id == id).all() 

def get_all_comment_by_user_id(db: Session, id):
    return db.query(Comment).filter(Comment.user_id == id).all() 



def get_all_likes_by_post_id(db: Session, id):
    return db.query(Like).filter(Like.post_id == id).all() 

def get_all_likes_by_user_id(db: Session, id):
    return db.query(Like).filter(Like.user_id == id).all() 


    
