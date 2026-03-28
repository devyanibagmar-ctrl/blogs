from fastapi import APIRouter, Depends, HTTPException
from sqlalchemy.orm import Session
from database import get_db
from models.blog import Blog
from schemas.blog import BlogCreate

router = APIRouter(prefix="/blogs", tags=["Blogs"])

@router.post("/")
def create_blog(blog: BlogCreate, db: Session = Depends(get_db)):
    new_blog = Blog(**blog.model_dump)
    db.add(new_blog)
    db.commit()
    return new_blog

@router.get("/")
def get_all(skip: int = 0, limit: int = 10, db: Session = Depends(get_db)):
    return db.query(Blog).offset(skip).limit(limit).all()

@router.delete("/{id}")
def delete_blog(id: int, db: Session = Depends(get_db)):
    blog = db.query(Blog).filter(Blog.id == id).first()

    if not blog:
        raise HTTPException(status_code=404, detail="Not found")

    db.delete(blog)
    db.commit()
    return {"msg": "Deleted"}