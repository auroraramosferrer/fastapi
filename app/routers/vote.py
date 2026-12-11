from fastapi import Response, status, HTTPException, Depends, FastAPI, APIRouter
from opentelemetry.context import get_current
from sqlalchemy.orm import Session
from websockets import Router
from typing import Optional

from app import oauth2 
from .. import models, schemas, utils, oauth2
from ..database import get_db
from app import database

router = APIRouter(
     prefix="/vote",
     tags=['Vote']
)

@router.post("/", status_code=status.HTTP_201_CREATED)
def vote(
    vote: schemas.Vote, 
    db: Session = Depends(database.get_db), 
    current_user: int = Depends(oauth2.get_current_user)):

    post = db.query(models.Post).filter(models.Post.id == vote.post_id).first()
    if not post:
        raise HTTPException(status_code=status.HTTP_404_NOT_FOUND,
                            detail=f"Post not found")

    vote_query = db.query(models.Vote).filter(models.Vote.post_id == vote.post_id, models.Vote.user_id == current_user.id)
    found_vote = vote_query.first()

    if (vote.dir == 1):
        if found_vote:
            raise HTTPException(status_code=status.HTTP_409_CONFLICT,
                                detail=f"user {current_user.id} already voted this post")
        new_vote = models.Vote(post_id = vote.post_id, user_id =current_user.id)
        db.add(new_vote)
        db.commit()
        return {"message": "Post successfully voted "}
    else: 
        if not found_vote:
            raise HTTPException(status_code=status.HTTP_404_NOT_FOUND,
                                detail=f"User hasn't vote this post yet")
        vote_query.delete(synchronize_session=False)
        db.commit()
        return {"message": "Vote successfully deleted"}