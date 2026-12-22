import pandas as pd

from agents.mood_agent import MoodAnalysisAgent
from agents.dietary_agent import DietaryAgent


class FoodRecommendationAgent:

    def __init__(self):

        self.agent_name = "AI Food Recommendation Agent"

        self.mood_agent = MoodAnalysisAgent()

        self.dietary_agent = DietaryAgent()

    def recommend_food(

        self,
        menu_df,
        mood="Just Hungry",
        dietary_preferences=None,
        health_preferences=None,
        allergies=None,
        top_n=5

    ):

        dietary_preferences = dietary_preferences or []

        health_preferences = health_preferences or []

        allergies = allergies or []

        # --------------------------------
        # STEP 1: MOOD ANALYSIS
        # --------------------------------

        mood_result = self.mood_agent.analyze_mood(mood)

        mood_tags = mood_result["preferred_tags"]

        # --------------------------------
        # STEP 2: DIETARY FILTERING
        # --------------------------------

        dietary_result = self.dietary_agent.filter_menu(

            menu_df,

            dietary_preferences=dietary_preferences,

            allergies=allergies

        )

        filtered_menu = dietary_result["filtered_menu"].copy()

        if filtered_menu.empty:

            return {

                "recommendations": filtered_menu,

                "mood_analysis": mood_result,

                "excluded_items": dietary_result["excluded_items"],

                "warnings": dietary_result["warnings"],

                "message": (
                    "No menu items currently meet the selected "
                    "filters. Please consult restaurant staff."
                )

            }

        # --------------------------------
        # STEP 3: RECOMMENDATION SCORING
        # --------------------------------

        filtered_menu["recommendation_score"] = 0.0

        filtered_menu["recommendation_reason"] = ""

        for index, row in filtered_menu.iterrows():

            score = 0

            reasons = []

            # Mood matching

            row_tags = str(
                row.get("mood_tags", "")
            ).lower()

            for tag in mood_tags:

                if tag.lower() in row_tags:

                    score += 3

                    reasons.append(
                        f"Matches your {mood.lower()} preference"
                    )

            # Health preference matching

            health_tags = str(
                row.get("health_tags", "")
            ).lower()

            for preference in health_preferences:

                if preference.lower() in health_tags:

                    score += 2

                    reasons.append(
                        f"Matches your {preference} preference"
                    )

            # Availability

            availability = str(
                row.get("availability", "")
            ).lower()

            if availability in ["yes", "available", "true", "1"]:

                score += 2

            # Popular category preference

            category = str(
                row.get("category", "")
            ).lower()

            if category in ["main course", "healthy food"]:

                score += 1

            filtered_menu.at[
                index,
                "recommendation_score"
            ] = score

            filtered_menu.at[
                index,
                "recommendation_reason"
            ] = "; ".join(reasons) if reasons else (
                "Selected from available menu options."
            )

        # --------------------------------
        # STEP 4: SORT RECOMMENDATIONS
        # --------------------------------

        filtered_menu = filtered_menu.sort_values(

            by="recommendation_score",

            ascending=False

        )

        recommendations = filtered_menu.head(top_n)

        return {

            "recommendations": recommendations,

            "mood_analysis": mood_result,

            "excluded_items": dietary_result["excluded_items"],

            "warnings": dietary_result["warnings"],

            "message": (
                "Personalised food recommendations generated successfully."
            )

        }