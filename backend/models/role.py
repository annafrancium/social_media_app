from sqlalchemy import Column, Integer, String
from config.database import Base
from sqlalchemy.orm import relationship


class Role(Base):
    __tablename__ = "roles"

    role_id = Column(Integer, primary_key=True, index=True)
    role = Column(String(50), unique=True, nullable=False)

    users = relationship("User", back_populates="role")