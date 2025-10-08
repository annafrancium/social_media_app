from fastapi import Depends, HTTPException, APIRouter, status
from sqlalchemy.orm import Session
from structure.comment import CommentResponse, CommentTemplate
from models import Comment
from config.database import get_db
from utils.currentUser import get_current_user
from utils.validate import validate_content
from utils.getInfo import get_post_by_post_id_status, get_comment_by_comment_id, get_all_comment_by_user_id, get_all_comment_by_post_id, get_post_by_id
from utils.checkRole import registered_user_check
router = APIRouter(prefix="/user/comment")

@router.post("/create/{post_id}", response_model=CommentResponse, status_code=status.HTTP_201_CREATED)
def create_comment(
    post_id: int,
    comment: CommentTemplate,
    db: Session = Depends(get_db),
    curr_user = Depends(get_current_user)
):
    try:
        registered_user_check(curr_user.role_id)
        post = get_post_by_post_id_status(db, post_id, "accepted")
        if not post:
            raise HTTPException(status_code=404, detail="Post not found")

        new_comment = Comment(
            post_id = post_id,
            user_id=curr_user.id,  
            content=comment.content

        )
        validate_content(new_comment.content)
        db.add(new_comment)
        db.commit()
        db.refresh(new_comment)
        return new_comment

    except Exception as e:
        db.rollback()
        raise HTTPException(status_code=400, detail=f"Unexpected error: {str(e)}")



@router.patch("/update/{comment_id}", response_model=CommentResponse, status_code=status.HTTP_200_OK)
def update_comment(
    comment_id: int,
    update_data: CommentTemplate,
    db: Session = Depends(get_db),
    curr_user = Depends(get_current_user)
):
    try:
        registered_user_check(curr_user.role_id)
        comment = get_comment_by_comment_id(db,comment_id)
        if not comment:
            raise HTTPException(status_code=404, detail="Comment not found")

        if comment.user_id != curr_user.id:
            raise HTTPException(status_code=403, detail="You can edit only your own comments")

        comment.content = update_data.content
        validate_content(comment.content)
        db.commit()
        db.refresh(comment)
        return comment
    except Exception as e:
        db.rollback()
        raise HTTPException(status_code=400, detail=f"Unexpected error: {str(e)}")
    

@router.delete("/delete/{comment_id}", status_code=status.HTTP_200_OK)
def delete_comment(
    comment_id: int,
    db: Session = Depends(get_db),
    curr_user = Depends(get_current_user)
):
    try:
        registered_user_check(curr_user.role_id)
        comment = get_comment_by_comment_id(db,comment_id)
        post = get_post_by_id(db, comment.post_id)
        if not comment:
            raise HTTPException(status_code=404, detail="Comment not found")

        if comment.user_id != curr_user.id and post.user_id !=curr_user.id:
            raise HTTPException(status_code=403, detail="You can delete only your own comments")

        db.delete(comment)
        db.commit()
        return {"message": "Comment deleted successfully"}
    except Exception as e:
        db.rollback()
        raise HTTPException(status_code=400, detail=f"Unexpected error: {str(e)}")


@router.get("/postcomments/{post_id}", response_model=list[CommentResponse], status_code=status.HTTP_200_OK)
def comments_list_post(
    post_id: int,
    db: Session = Depends(get_db),
):
    try:
        comments = get_all_comment_by_post_id(db, post_id)
        if not comments:
            raise HTTPException(status_code=404, detail="You have not made any comments yet")
        return comments
    except Exception as e:
        raise HTTPException(status_code=400, detail=f"Unexpected error: {str(e)}")


@router.get("/all-comments", response_model=list[CommentResponse], status_code=status.HTTP_200_OK)
def all_comments(
    db: Session = Depends(get_db),
    curr_user = Depends(get_current_user)
):
    try:
        registered_user_check(curr_user.role_id)

        comments = get_all_comment_by_user_id(db, curr_user.id)
        if not comments:
            raise HTTPException(status_code=404, detail="You have not made any comments yet")
        return comments
    except Exception as e:
        raise HTTPException(status_code=400, detail=f"Unexpected error: {str(e)}")