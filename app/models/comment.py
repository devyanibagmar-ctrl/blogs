from sqlalchemy import Column,Integer,String,ForeignKey
from database import Base

class Comment(Base):
    __tablename__ = "comments"
    
    id=Column(Integer,primary_key=True)
    text=Column(String(500))

    blog_id=Column(Integer,ForeignKey("blogs.id"))
