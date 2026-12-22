class CustomerAgent:

    def __init__(self):
        self.agent_name = "Customer Intelligence Agent"

    def create_customer_profile(
        self,
        customer_name,
        phone_number=None,
        mood=None,
        dietary_preferences=None,
        health_preferences=None,
        allergies=None,
        table_number=None
    ):

        profile = {
            "customer_name": customer_name,
            "phone_number": phone_number,
            "mood": mood,
            "dietary_preferences": dietary_preferences or [],
            "health_preferences": health_preferences or [],
            "allergies": allergies or [],
            "table_number": table_number
        }

        return profile

    def validate_customer_profile(self, profile):

        if not profile.get("customer_name"):
            return {
                "valid": False,
                "message": "Customer name is required."
            }

        return {
            "valid": True,
            "message": "Customer profile created successfully."
        }

    def get_customer_summary(self, profile):

        return {
            "customer": profile.get("customer_name"),
            "mood": profile.get("mood"),
            "dietary_preferences": profile.get(
                "dietary_preferences"
            ),
            "health_preferences": profile.get(
                "health_preferences"
            ),
            "allergies": profile.get("allergies"),
            "table": profile.get("table_number")
        }