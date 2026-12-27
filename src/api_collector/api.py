
import logging

import requests
from fastapi import Depends, FastAPI, HTTPException
from pydantic import BaseModel, ConfigDict
from sqlalchemy import select, text
from sqlalchemy.exc import SQLAlchemyError
from sqlalchemy.orm import Session

from api_collector.database import Base, SessionLocal, engine
from api_collector.models import Post
from api_collector.services import fetch_posts

from fastapi.middleware.cors import CORSMiddleware

logging.basicConfig(level=logging.INFO)
logger = logging.getLogger(__name__)

Base.metadata.create_all(bind=engine)

app = FastAPI(
    title="API Collector",
    description="Collect and manage posts.",
    version="1.0.0",
)

app.add_middleware(
    CORSMiddleware,
    allow_origins=["http://localhost:5173"],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)


class PostResponse(BaseModel):
    model_config = ConfigDict(from_attributes=True)

    id: int
    user_id: int
    title: str
    body: str

class PostCreate(BaseModel):
    user_id: int
    title: str
    body: str


class PostUpdate(BaseModel):
    title: str | None = None
    body: str | None = None

def get_db():
    db = SessionLocal()

    try:
        yield db
    finally:
        db.close()


@app.get("/")
def root():
    return {"message": "Welcome to API Collector!"}


@app.get("/health")
def health_check():
    return {"status": "healthy"}


@app.post("/posts/import")
def import_posts(db: Session = Depends(get_db)):
    try:
        external_posts = fetch_posts()

        for item in external_posts:
            post = Post(
                id=item["id"],
                user_id=item["userId"],
                title=item["title"],
                body=item["body"],
            )

            db.merge(post)

        db.commit()

        return {
            "message": "Posts imported successfully.",
            "imported": len(external_posts),
        }

    except requests.RequestException:
        db.rollback()
        raise HTTPException(
            status_code=502,
            detail="Unable to retrieve posts from the external API.",
        )

    except (SQLAlchemyError, ValueError, KeyError):
        db.rollback()
        logger.exception("Post import failed.")

        raise HTTPException(
            status_code=500,
            detail="Unable to import posts.",
        )


@app.get("/posts", response_model=list[PostResponse])
def get_posts(
    user_id: int | None = None,
    db: Session = Depends(get_db),
):
    statement = select(Post)

    if user_id is not None:
        statement = statement.where(Post.user_id == user_id)

    return db.scalars(statement).all()

@app.post("/posts", response_model=PostResponse, status_code=201)
def create_post(
    post_data: PostCreate,
    db: Session = Depends(get_db),
):
    try:
        db.execute(
            text(
                "SELECT setval("
                "pg_get_serial_sequence('posts', 'id'), "
                "(SELECT MAX(id) FROM posts)"
                ")"
            )
        )

        new_post = Post(
            user_id=post_data.user_id,
            title=post_data.title,
            body=post_data.body,
        )

        db.add(new_post)
        db.commit()
        db.refresh(new_post)

        return new_post

    except SQLAlchemyError:
        db.rollback()
        logger.exception("Post creation failed.")
        raise HTTPException(
            status_code=500,
            detail="Unable to create post.",
        )

@app.delete("/posts/{post_id}", status_code=204)
def delete_post(post_id: int, db: Session = Depends(get_db),):
    post = db.get(Post, post_id)

    if post is None:
        raise HTTPException(status_code=404, detail="Post not found.")

    try:
        db.delete(post)
        db.commit()

    except SQLAlchemyError:
        db.rollback()
        logger.exception("Post deletion failed.")
        raise HTTPException(status_code=500, detail="Unable to delete post.")


@app.patch("/posts/{post_id}", response_model=PostResponse)
def update_post(post_id: int, post_data: PostUpdate, db: Session = Depends(get_db)):
    post = db.get(Post, post_id)

    if post is None:
        raise HTTPException(
            status_code=404,
            detail="Post not found.",
        )

    try:
        updates = post_data.model_dump(
            exclude_unset=True,
            exclude_none=True,
        )

        for field, value in updates.items():
            setattr(post, field, value)

        db.commit()
        db.refresh(post)

        return post

    except SQLAlchemyError:
        db.rollback()
        logger.exception("Post update failed.")
        raise HTTPException(status_code=500, detail="Unable to update post.",)