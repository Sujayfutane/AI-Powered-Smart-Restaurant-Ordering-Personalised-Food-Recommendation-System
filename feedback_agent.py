from database.db_manager import (
    add_feedback,
    get_feedback
)


class FeedbackAgent:

    def __init__(self):

        self.agent_name = "Customer Feedback Intelligence Agent"

    def submit_feedback(

        self,
        customer_id,
        order_id,
        rating,
        comments=""

    ):

        try:

            if not 1 <= int(rating) <= 5:

                return {

                    "success": False,

                    "message": "Rating must be between 1 and 5."

                }

            result = add_feedback(

                customer_id=customer_id,

                order_id=order_id,

                rating=int(rating),

                comments=comments

            )

            return {

                "success": True,

                "message": "Feedback submitted successfully.",

                "result": result

            }

        except Exception as error:

            return {

                "success": False,

                "message": str(error)

            }

    def get_feedback_report(self):

        try:

            feedback = get_feedback()

            return feedback

        except Exception as error:

            return {

                "error": str(error)

            }