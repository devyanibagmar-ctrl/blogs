from fastapi import APIRouter, Depends
from sqlalchemy.orm import Session
from database import get_db
from models.comment import Comment

router = APIRouter(prefix="/comments", tags=["Comments"])

@router.post("/")
def add_comment(text: str, blog_id: int, db: Session = Depends(get_db)):
    comment = Comment(text=text, blog_id=blog_id)
    db.add(comment)
    db.commit()
    return comment