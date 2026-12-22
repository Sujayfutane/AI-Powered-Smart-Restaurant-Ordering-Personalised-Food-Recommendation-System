from database.db_manager import get_recipe


class RecipeAgent:

    def __init__(self):

        self.agent_name = "AI Recipe Assistant"

    def get_recipe_details(self, food_id):

        try:

            recipe = get_recipe(food_id)

            if recipe is None:

                return {

                    "success": False,

                    "message": "Recipe not found."

                }

            if hasattr(recipe, "empty") and recipe.empty:

                return {

                    "success": False,

                    "message": "Recipe not found."

                }

            if isinstance(recipe, dict):

                recipe_data = recipe

            elif hasattr(recipe, "iloc"):

                recipe_data = recipe.iloc[0].to_dict()

            else:

                recipe_data = dict(recipe)

            return {

                "success": True,

                "agent": self.agent_name,

                "recipe": recipe_data

            }

        except Exception as error:

            return {

                "success": False,

                "message": str(error)

            }

    def format_recipe(self, recipe_data):

        return {

            "food_name": recipe_data.get("food_name"),

            "ingredients": recipe_data.get(
                "ingredients_quantity"
            ),

            "preparation_steps": recipe_data.get(
                "preparation_steps"
            ),

            "preparation_time": recipe_data.get(
                "preparation_time"
            ),

            "cooking_time": recipe_data.get(
                "cooking_time"
            ),

            "servings": recipe_data.get("servings"),

            "equipment": recipe_data.get("equipment"),

            "chef_tips": recipe_data.get("chef_tips")

        }