from typing import List, Optional

from models.feedback import CreateFeedback, Feedback

from .base_repository import BaseRepository


class FeedbackRepository(BaseRepository):
    def create(self, create_feedback: CreateFeedback) -> Feedback:
        sql = """
            INSERT INTO feedback (customer_id, bill_id, rating, comments)
            VALUES (?, ?, ?, ?)
            RETURNING feedback_id
        """
        feedback_id = self.db.insert_returning(
            sql,
            (
                create_feedback.customer_id,
                create_feedback.bill_id,
                create_feedback.rating,
                create_feedback.comments,
            ),
        )
        feedback = self.get_by_id(feedback_id)
        if not feedback:
            raise ValueError("Feedback could not be created")
        return feedback

    def get_by_id(self, feedback_id: int) -> Optional[Feedback]:
        sql = """
            SELECT
                feedback_id,
                customer_id,
                bill_id,
                rating,
                comments,
                created_date,
                updated_date
            FROM feedback
            WHERE feedback_id = ?
        """
        columns, row = self.db.read_one(sql, (feedback_id,))
        if row:
            return Feedback(**dict(zip(columns, row)))
        return None

    def get_all(self) -> List[Feedback]:
        sql = """
            SELECT
                feedback_id,
                customer_id,
                bill_id,
                rating,
                comments,
                created_date,
                updated_date
            FROM feedback
            ORDER BY feedback_id DESC
        """
        columns, rows = self.db.read_all(sql)
        return [Feedback(**dict(zip(columns, row))) for row in rows]
