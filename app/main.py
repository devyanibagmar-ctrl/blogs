from fastapi import FastAPI
from database import Base, engine
from routers import auth, blog, comment

Base.metadata.create_all(bind=engine)

app = FastAPI(title="Production Blog API")

app.include_router(auth.router)
app.include_router(blog.router)
app.include_router(comment.router)