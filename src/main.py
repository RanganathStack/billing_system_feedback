from typing import List

import pyodbc
from fastapi import Depends, FastAPI, HTTPException, status

from core.feedback_service import FeedbackService
from models.feedback import CreateFeedback, Feedback
from settings import Settings


settings = Settings()
app = FastAPI(
    title=settings.app_name,
    description=settings.app_description,
    version=settings.app_version,
)


def get_feedback_service() -> FeedbackService:
    return FeedbackService()


def handle_database_error(exc: pyodbc.Error) -> None:
    raise HTTPException(
        status_code=status.HTTP_500_INTERNAL_SERVER_ERROR,
        detail="Database schema is out of sync. Run sql/002_alter.sql against the current database and try again.",
    ) from exc


@app.get("/health")
def health_check() -> dict[str, str]:
    return {"status": "ok"}


@app.post("/feedback", response_model=Feedback, status_code=status.HTTP_201_CREATED)
def create_feedback(
    payload: CreateFeedback,
    service: FeedbackService = Depends(get_feedback_service),
) -> Feedback:
    try:
        return service.create_feedback(
            customer_id=payload.customer_id,
            bill_id=payload.bill_id,
            rating=payload.rating,
            comments=payload.comments,
        )
    except ValueError as exc:
        raise HTTPException(status_code=status.HTTP_400_BAD_REQUEST, detail=str(exc)) from exc
    except pyodbc.Error as exc:
        handle_database_error(exc)


@app.get("/feedback", response_model=List[Feedback])
def get_feedback_list(
    service: FeedbackService = Depends(get_feedback_service),
) -> List[Feedback]:
    try:
        return service.get_all_feedback()
    except pyodbc.Error as exc:
        handle_database_error(exc)


@app.get("/feedback/{feedback_id}", response_model=Feedback)
def get_feedback(
    feedback_id: int,
    service: FeedbackService = Depends(get_feedback_service),
) -> Feedback:
    try:
        feedback = service.get_feedback(feedback_id)
    except pyodbc.Error as exc:
        handle_database_error(exc)
    if not feedback:
        raise HTTPException(status_code=status.HTTP_404_NOT_FOUND, detail="Feedback not found")
    return feedback
