from fastapi import Depends, HTTPException, APIRouter, status
from sqlalchemy.orm import Session
from structure.post import PostTemplate, PostResponse
from models import Post
from config.database import get_db
from utils.currentUser import get_current_user
from utils.validate import validate_content
from utils.getInfo import get_post_by_id, get_post_by_id_status, get_all_posts_by_user_id, get_all_posts
from utils.checkRole import registered_user_check

router = APIRouter(prefix="/user/post")

@router.post("/create", response_model=PostResponse, status_code=status.HTTP_201_CREATED)
def create_post(
    post: PostTemplate,
    db: Session = Depends(get_db),
    curr_user = Depends(get_current_user)
):
    try:
        registered_user_check(curr_user.role_id)

        new_post = Post(
            user_id=curr_user.id,  
            content=post.content,
            status= "pending"    
        )
        validate_content(new_post.content)
        db.add(new_post)
        db.commit()
        db.refresh(new_post)
        return new_post

    except Exception as e:
        db.rollback()
        raise HTTPException(status_code=400, detail=f"Unexpected error: {str(e)}")



@router.patch("/update/{post_id}", response_model=PostResponse, status_code=status.HTTP_200_OK)
def update_post(
    post_id: int,
    update_post: PostTemplate,
    db: Session = Depends(get_db),
    curr_user = Depends(get_current_user)
):
    try:
        registered_user_check(curr_user.role_id)

        
        post = get_post_by_id(db, post_id)
        if not post:
            raise Exception("Post not found.")
        
        if post.user_id != curr_user.id:
            raise Exception("You can edit only your post")

        post.content = update_post.content
        post.status = "pending"
        validate_content(post.content)
        db.commit()
        db.refresh(post)
        return post

    except Exception as e:
        db.rollback()
        raise HTTPException(status_code=400, detail=f"Unexpected error: {str(e)}")


@router.delete("/delete/{post_id}", status_code=status.HTTP_200_OK)
def delete_post(
    post_id: int,
    db: Session = Depends(get_db),
    curr_user = Depends(get_current_user)
):
    try:
        registered_user_check(curr_user.role_id)
        post = get_post_by_id(db, post_id)
        if not post:
            raise Exception("Post not found.")
        
        if post.user_id != curr_user.id:
            raise Exception("You can delete only your post")

        db.delete(post)
        db.commit()
        return "Post has been successfully deleted."

    except Exception as e:
        db.rollback()
        raise HTTPException(status_code=400, detail=f"Unexpected error: {str(e)}")


@router.get("/all-myposts", response_model=list[PostResponse], status_code=status.HTTP_200_OK)
def list_all_my_posts(
    db: Session = Depends(get_db), 
    curr_user = Depends(get_current_user)):

    try:
        registered_user_check(curr_user.role_id)

        posts = get_all_posts_by_user_id(db, curr_user.id)

        if not posts:
            raise HTTPException(
                status_code=status.HTTP_404_NOT_FOUND,
                detail="You have not created any posts yet"
            )

        return posts

    except Exception as e:
        raise HTTPException(status_code=400, detail=f"Unexpected error: {str(e)}")

@router.get("/my-accepted-posts", response_model=list[PostResponse], status_code=status.HTTP_200_OK)
def list_approved_posts(
    db: Session = Depends(get_db), 
    curr_user = Depends(get_current_user)):
    try:
        registered_user_check(curr_user.role_id)

        posts = get_post_by_id_status(db, curr_user.id, "accepted")

        if not posts:
            raise HTTPException(
                status_code=status.HTTP_404_NOT_FOUND,
                detail="NO accepted posts"
            )

        return posts

    except Exception as e:
        raise HTTPException(status_code=400, detail=f"Unexpected error: {str(e)}")
    
@router.get("/my-rejected-posts", response_model=list[PostResponse], status_code=status.HTTP_200_OK)
def list_approved_posts(
    db: Session = Depends(get_db), 
    curr_user = Depends(get_current_user)):
    try:
        registered_user_check(curr_user.role_id)

        posts = get_post_by_id_status(db, curr_user.id, "rejected")

        if not posts:
            raise HTTPException(
                status_code=status.HTTP_404_NOT_FOUND,
                detail="NO rejected posts"
            )

        return posts

    except Exception as e:
        raise HTTPException(status_code=400, detail=f"Unexpected error: {str(e)}")
    
@router.get("/my-pending-posts", response_model=list[PostResponse], status_code=status.HTTP_200_OK)
def list_approved_posts(
    db: Session = Depends(get_db), 
    curr_user = Depends(get_current_user)):
    try:
        registered_user_check(curr_user.role_id)

        posts = get_post_by_id_status(db, curr_user.id, "pending")

        if not posts:
            raise HTTPException(
                status_code=status.HTTP_404_NOT_FOUND,
                detail="NO pending posts"
            )

        return posts

    except Exception as e:
        raise HTTPException(status_code=400, detail=f"Unexpected error: {str(e)}")
    
@router.get("/all-posts", response_model=list[PostResponse], status_code=status.HTTP_200_OK)
def list_all_my_posts(
    db: Session = Depends(get_db), 
    curr_user = Depends(get_current_user)):

    try:
        registered_user_check(curr_user.role_id)

        posts = get_all_posts(db)

        if not posts:
            raise HTTPException(
                status_code=status.HTTP_404_NOT_FOUND,
                detail="No posts found."
            )

        return posts

    except Exception as e:
        raise HTTPException(status_code=400, detail=f"Unexpected error: {str(e)}")

    
    