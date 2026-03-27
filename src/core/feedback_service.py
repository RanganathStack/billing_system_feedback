from typing import List, Optional

from models.feedback import CreateFeedback, Feedback
from repository.feedback import FeedbackRepository


class FeedbackService:
    def __init__(self):
        self.repo = FeedbackRepository()

    def create_feedback(
        self,
        customer_id: int,
        rating: int,
        comments: str,
        bill_id: Optional[int] = None,
    ) -> Feedback:
        normalized_comments = comments.strip()
        if len(normalized_comments) < 3:
            raise ValueError("Comments must be at least 3 characters long")

        if rating < 1 or rating > 5:
            raise ValueError("Rating must be between 1 and 5")

        create_feedback = CreateFeedback(
            customer_id=customer_id,
            bill_id=bill_id,
            rating=rating,
            comments=normalized_comments,
        )
        return self.repo.create(create_feedback)

    def get_feedback(self, feedback_id: int) -> Optional[Feedback]:
        return self.repo.get_by_id(feedback_id)

    def get_all_feedback(self) -> List[Feedback]:
        return self.repo.get_all()
