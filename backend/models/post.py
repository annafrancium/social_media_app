from sqlalchemy import Column, Integer, DateTime, func, Enum, ForeignKey, String, Enum
from sqlalchemy.orm import relationship
from config.database import Base
import enum

class PostStatus(enum.Enum):
    pending = "pending" 
    accepted = "accepted"
    rejected = "rejected"

class Post(Base):
    __tablename__ = "posts"
    post_id = Column(Integer, primary_key=True, index=True)
    content = Column(String(500), nullable=False)
    user_id = Column(Integer, ForeignKey("users.id"), nullable=False)
    status = Column(Enum(PostStatus), nullable=False, default=PostStatus.pending)
    created_at = Column(DateTime(timezone=True), server_default=func.now())

    user = relationship("User", back_populates="posts")
    comments = relationship("Comment", back_populates="post", cascade="all, delete-orphan")
    likes = relationship("Like", back_populates="post", cascade="all, delete-orphan")