import sys

from database.db_manager import (
    setup_database,
    get_menu
)

from agents.customer_agent import CustomerAgent

from agents.mood_agent import MoodAnalysisAgent

from agents.dietary_agent import DietaryAgent

from agents.recommendation_agent import (
    FoodRecommendationAgent
)


def test_agents():

    print("\n" + "=" * 55)

    print("SMART RESTAURANT MULTI-AGENT SYSTEM TEST")

    print("=" * 55)

    # --------------------------------
    # DATABASE INITIALIZATION
    # --------------------------------

    print("\n1. Initializing database...")

    setup_database()

    menu = get_menu()

    print("Database initialized.")

    print("Available menu records:", len(menu))

    if menu.empty:

        print("ERROR: Menu is empty.")

        sys.exit(1)

    # --------------------------------
    # CUSTOMER AGENT
    # --------------------------------

    print("\n2. Testing Customer Agent...")

    customer_agent = CustomerAgent()

    customer = customer_agent.create_customer_profile(

        customer_name="Test Customer",

        mood="Happy",

        dietary_preferences=["Vegetarian"],

        health_preferences=["Healthy Food"],

        allergies=[],

        table_number="T01"

    )

    validation = customer_agent.validate_customer_profile(
        customer
    )

    print(customer)

    print(validation)

    # --------------------------------
    # MOOD AGENT
    # --------------------------------

    print("\n3. Testing Mood Analysis Agent...")

    mood_agent = MoodAnalysisAgent()

    mood_result = mood_agent.analyze_mood("Happy")

    print(mood_result)

    # --------------------------------
    # DIETARY AGENT
    # --------------------------------

    print("\n4. Testing Dietary Agent...")

    dietary_agent = DietaryAgent()

    dietary_result = dietary_agent.filter_menu(

        menu,

        dietary_preferences=["Vegetarian"],

        allergies=[]

    )

    print(
        "Filtered menu records:",
        len(dietary_result["filtered_menu"])
    )

    # --------------------------------
    # RECOMMENDATION AGENT
    # --------------------------------

    print("\n5. Testing Recommendation Agent...")

    recommendation_agent = FoodRecommendationAgent()

    result = recommendation_agent.recommend_food(

        menu_df=menu,

        mood="Happy",

        dietary_preferences=["Vegetarian"],

        health_preferences=["Healthy Food"],

        allergies=[],

        top_n=5

    )

    print("\nRecommendation Message:")

    print(result["message"])

    print("\nRecommended Food:")

    if not result["recommendations"].empty:

        columns = [
            column
            for column in [
                "food_id",
                "food_name",
                "category",
                "price",
                "recommendation_score",
                "recommendation_reason"
            ]
            if column in result["recommendations"].columns
        ]

        print(
            result["recommendations"][columns].to_string(
                index=False
            )
        )

    else:

        print("No recommendations available.")

    # --------------------------------
    # WARNINGS
    # --------------------------------

    print("\n6. Agent Warnings:")

    for warning in result["warnings"]:

        print("-", warning)

    # --------------------------------
    # COMPLETION
    # --------------------------------

    print("\n" + "=" * 55)

    print("MULTI-AGENT TEST COMPLETED")

    print("=" * 55)


if __name__ == "__main__":

    test_agents()