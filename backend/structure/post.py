from pydantic import BaseModel

class PostTemplate(BaseModel):
    content : str

class PostResponse(BaseModel):
    post_id: int
    user_id: int
    username: str
    content: str
    status: str
    like_count: int
    comment_count: int




