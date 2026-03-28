from database import Base
from sqlalchemy import Column,Integer,String,ForeignKey

class Blog(Base):
    __tablename__ = "blogs"

    id=Column(Integer,primary_key=True)
    title=Column(String(255))
    content=Column(String(1000))
    user_id=Column(Integer,ForeignKey("users.id"))
