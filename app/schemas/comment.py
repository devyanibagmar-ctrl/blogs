from pydantic import BaseModel
from typing import Optional
from datetime import datetime

#  Base Schema (common fields)
class CommentBase(BaseModel):
    content: str


# Create Comment (POST)
class CommentCreate(CommentBase):
    blog_id: int


# Update Comment (PUT)
class CommentUpdate(BaseModel):
    content: Optional[str] = None


#  Response Schema (GET)
class CommentResponse(CommentBase):
    id: int
    blog_id: int
    created_at: datetime

    class Config:
        from_attributes = True   #  for SQLAlchemy ORM