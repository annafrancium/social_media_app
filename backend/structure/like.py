from pydantic import BaseModel

class LikeResponse(BaseModel):
    like_id: int
    post_id: int
    username: str