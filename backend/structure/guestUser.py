from pydantic import BaseModel

class GuestPostResponse(BaseModel):
    user_id: int
    username: str
    post_id: int
    content: str
    like_count: int
    comment_count: int
