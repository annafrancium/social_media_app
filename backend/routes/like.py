from fastapi import APIRouter, Depends, HTTPException, status
from sqlalchemy.orm import Session
from models.like import Like
from models.post import Post
from config.database import get_db
from utils.currentUser import get_current_user
from utils.getInfo import get_post_by_id, get_all_likes_by_post_id, get_all_likes_by_user_id
from structure.like import LikeResponse
from utils.checkRole import registered_user_check



router = APIRouter(prefix="/user/like")

@router.post("/{post_id}", status_code=status.HTTP_200_OK)
def like_dislike_switch(
    post_id: int,
    db: Session = Depends(get_db),
    curr_user = Depends(get_current_user)
):

    registered_user_check(curr_user.role_id)
    post = get_post_by_id(db, post_id)
    if not post:
        raise HTTPException(status_code=404, detail="Post not found")

    existing_like = db.query(Like).filter(
        Like.post_id == post_id,
        Like.user_id == curr_user.id
    ).first()

    if existing_like:
        db.delete(existing_like)
        db.commit()
        return {"message": "Post unliked"}
    else:
        new_like = Like(user_id=curr_user.id, post_id=post_id)
        db.add(new_like)
        db.commit()
        db.refresh(new_like)
        return {"message": "Post liked"}
    

@router.get("/postlikes/{post_id}", response_model=list[LikeResponse], status_code=status.HTTP_200_OK)
def comments_list_post(
    post_id: int,
    db: Session = Depends(get_db),
        curr_user = Depends(get_current_user)

):
    try:

        registered_user_check(curr_user.role_id)
        comments = get_all_likes_by_post_id(db, post_id)
        if not comments:
            raise HTTPException(status_code=404, detail="No likes yet")
        return comments
    except Exception as e:
        raise HTTPException(status_code=400, detail=f"Unexpected error: {str(e)}")
    

# @router.get("/postlikes/{post_id}", response_model=list[LikeResponse], status_code=status.HTTP_200_OK)
# def comments_list_post(
#     post_id: int,
#     db: Session = Depends(get_db),
#     curr_user = Depends(get_current_user)

# ):
#     try:
#         registered_user_check(curr_user.role_id)
#         likes = get_all_likes_by_user_id(db, curr_user.user_id)
#         if not likes:
#             raise HTTPException(status_code=404, detail="No likes yet")
#         return [like.post_id for like in likes]
#     except Exception as e:
#         raise HTTPException(status_code=400, detail=f"Unexpected error: {str(e)}")

