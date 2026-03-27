from datetime import datetime
from typing import Optional

from pydantic import BaseModel, Field


class Feedback(BaseModel):
    feedback_id: int
    customer_id: int
    bill_id: Optional[int] = None
    rating: int
    comments: str
    created_date: datetime
    updated_date: datetime


class CreateFeedback(BaseModel):
    customer_id: int
    bill_id: Optional[int] = None
    rating: int = Field(ge=1, le=5)
    comments: str = Field(min_length=3, max_length=1000)
