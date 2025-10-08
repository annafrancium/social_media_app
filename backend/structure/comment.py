from pydantic import BaseModel

class CommentTemplate(BaseModel):
    content : str

class CommentResponse(BaseModel):
    comment_id: int
    user_id: int
    post_id: int
    content: str

