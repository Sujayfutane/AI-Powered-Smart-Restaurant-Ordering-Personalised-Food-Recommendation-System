import pandas as pd


class DietaryAgent:

    def __init__(self):

        self.agent_name = "Dietary Intelligence Agent"

        self.dietary_rules = {

            "Vegetarian": {
                "allowed": ["Vegetarian", "Vegan"]
            },

            "Non-Vegetarian": {
                "allowed": [
                    "Vegetarian",
                    "Non-Vegetarian",
                    "Vegan"
                ]
            },

            "Vegan": {
                "allowed": ["Vegan"]
            }
        }

        self.allergen_keywords = {

            "milk": [
                "milk", "cream", "butter", "cheese",
                "paneer", "yogurt", "curd"
            ],

            "dairy": [
                "milk", "cream", "butter", "cheese",
                "paneer", "yogurt", "curd"
            ],

            "gluten": [
                "wheat", "flour", "bread", "maida",
                "pasta", "noodles", "roti"
            ],

            "peanuts": [
                "peanut", "groundnut"
            ],

            "soy": [
                "soy", "soya", "soybean"
            ],

            "eggs": [
                "egg"
            ],

            "fish": [
                "fish"
            ],

            "shellfish": [
                "shellfish", "prawn", "shrimp", "crab"
            ]
        }

    def filter_menu(
        self,
        menu_df,
        dietary_preferences=None,
        allergies=None
    ):

        dietary_preferences = dietary_preferences or []
        allergies = allergies or []

        if menu_df.empty:

            return {
                "filtered_menu": menu_df.copy(),
                "excluded_items": [],
                "warnings": ["No menu items are available."]
            }

        filtered = menu_df.copy()

        excluded_items = []
        warnings = []

        # --------------------------------
        # DIETARY PREFERENCE FILTERING
        # --------------------------------

        if "Vegan" in dietary_preferences:

            if "food_type" in filtered.columns:

                allowed = ["vegan"]

                filtered = filtered[
                    filtered["food_type"]
                    .astype(str)
                    .str.lower()
                    .isin(allowed)
                ]

            else:

                filtered = filtered.iloc[0:0]

        elif "Vegetarian" in dietary_preferences:

            if "food_type" in filtered.columns:

                allowed = ["vegetarian", "vegan"]

                filtered = filtered[
                    filtered["food_type"]
                    .astype(str)
                    .str.lower()
                    .isin(allowed)
                ]

        elif "Non-Vegetarian" in dietary_preferences:

            pass

        # Jain compatibility cannot be inferred from ordinary
        # vegetarian classification.
        if "Jain" in dietary_preferences:

            warnings.append(
                "Jain compatibility is not verified in the current "
                "menu dataset. Please ask restaurant staff to confirm "
                "ingredients and preparation."
            )

            filtered = filtered.iloc[0:0]

        # --------------------------------
        # ALLERGY FILTERING
        # --------------------------------

        if allergies:

            safe_rows = []

            for _, row in filtered.iterrows():

                ingredients = str(
                    row.get("ingredients", "")
                ).lower()

                allergens = str(
                    row.get("allergens", "")
                ).lower()

                food_name = str(
                    row.get("food_name", "")
                )

                exclusion_reason = None

                for allergy in allergies:

                    allergy = str(allergy).strip().lower()

                    keywords = self.allergen_keywords.get(
                        allergy,
                        [allergy]
                    )

                    if any(
                        keyword in ingredients
                        or keyword in allergens
                        for keyword in keywords
                    ):

                        exclusion_reason = (
                            f"Potential {allergy} exposure"
                        )

                        break

                    if not allergens.strip() or allergens in [
                        "nan",
                        "none"
                    ]:

                        exclusion_reason = (
                            "Allergen information is incomplete; "
                            "staff verification is required."
                        )

                        break

                if exclusion_reason:

                    excluded_items.append({
                        "food_name": food_name,
                        "reason": exclusion_reason
                    })

                else:

                    safe_rows.append(row)

            filtered = pd.DataFrame(
                safe_rows,
                columns=menu_df.columns
            )

            warnings.append(
                "Allergen information must be verified by restaurant "
                "staff, including possible cross-contact during "
                "preparation. Recommendations are not a guarantee "
                "of allergen safety."
            )

        # --------------------------------
        # HEALTH PREFERENCE NOTICE
        # --------------------------------

        warnings.append(
            "Health-related preferences are informational only. "
            "Nutrition values must be verified before being used "
            "for dietary or medical decisions."
        )

        return {

            "filtered_menu": filtered,

            "excluded_items": excluded_items,

            "warnings": warnings

        }