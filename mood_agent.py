class MoodAnalysisAgent:

    def __init__(self):

        self.agent_name = "Mood Analysis Agent"

        self.mood_mapping = {

            "Happy": {
                "tags": ["comfort", "dessert", "refreshing"],
                "message": "Here are some enjoyable food options."
            },

            "Sad": {
                "tags": ["comfort", "warm", "soup"],
                "message": "Here are some comforting food options."
            },

            "Stressed": {
                "tags": ["light", "healthy", "refreshing"],
                "message": "Here are some lighter food options."
            },

            "Tired": {
                "tags": ["energy", "protein", "healthy"],
                "message": "Explore these filling food options."
            },

            "Energetic": {
                "tags": ["protein", "healthy", "fresh"],
                "message": "Here are some fresh and filling options."
            },

            "Relaxed": {
                "tags": ["comfort", "light", "refreshing"],
                "message": "Here are some relaxed dining options."
            },

            "Not Feeling Well": {
                "tags": ["light", "soup", "simple"],
                "message": "Here are some simple food options."
            },

            "Just Hungry": {
                "tags": ["filling", "main course", "popular"],
                "message": "Here are some satisfying meal options."
            }
        }

    def analyze_mood(self, mood):

        mood = str(mood).strip()

        result = self.mood_mapping.get(
            mood,
            {
                "tags": [],
                "message": "Explore our restaurant menu."
            }
        )

        return {
            "agent": self.agent_name,
            "selected_mood": mood,
            "preferred_tags": result["tags"],
            "explanation": result["message"]
        }