# ============================================================
# AI POWERED SMART RESTAURANT ORDERING SYSTEM
# STEP 3: RESTAURANT DATASET GENERATION
# ============================================================

import os
import pandas as pd

# ------------------------------------------------------------
# CREATE DATA DIRECTORY
# ------------------------------------------------------------

os.makedirs("data", exist_ok=True)

# ------------------------------------------------------------
# 1. FOOD MENU DATASET
# ------------------------------------------------------------

menu_data = [

    {
        "food_id": 101,
        "food_name": "Paneer Butter Masala",
        "category": "Main Course",
        "cuisine": "Indian",
        "food_type": "Vegetarian",
        "price": 240,
        "ingredients": "Paneer, Tomato, Butter, Cream, Onion, Spices",
        "preparation_time": 25,
        "calories": 420,
        "availability": "Available",
        "allergens": "Milk",
        "mood_tags": "Happy, Comfort, Relaxed",
        "health_tags": "Protein Source",
        "image": "paneer_butter_masala.jpg",
        "recipe_id": 1001
    },

    {
        "food_id": 102,
        "food_name": "Vegetable Biryani",
        "category": "Main Course",
        "cuisine": "Indian",
        "food_type": "Vegetarian",
        "price": 220,
        "ingredients": "Rice, Carrot, Beans, Peas, Spices",
        "preparation_time": 35,
        "calories": 380,
        "availability": "Available",
        "allergens": "",
        "mood_tags": "Happy, Energetic, Comfort",
        "health_tags": "Vegetable Rich",
        "image": "vegetable_biryani.jpg",
        "recipe_id": 1002
    },

    {
        "food_id": 103,
        "food_name": "Dal Tadka",
        "category": "Main Course",
        "cuisine": "Indian",
        "food_type": "Vegetarian",
        "price": 160,
        "ingredients": "Yellow Lentils, Tomato, Onion, Garlic, Spices",
        "preparation_time": 20,
        "calories": 210,
        "availability": "Available",
        "allergens": "",
        "mood_tags": "Relaxed, Comfort, Not Feeling Well",
        "health_tags": "Protein Source, Fiber Source",
        "image": "dal_tadka.jpg",
        "recipe_id": 1003
    },

    {
        "food_id": 104,
        "food_name": "Masala Dosa",
        "category": "Breakfast",
        "cuisine": "South Indian",
        "food_type": "Vegetarian",
        "price": 120,
        "ingredients": "Rice, Urad Dal, Potato, Onion, Spices",
        "preparation_time": 20,
        "calories": 300,
        "availability": "Available",
        "allergens": "",
        "mood_tags": "Happy, Energetic",
        "health_tags": "Vegetarian",
        "image": "masala_dosa.jpg",
        "recipe_id": 1004
    },

    {
        "food_id": 105,
        "food_name": "Idli Sambar",
        "category": "Breakfast",
        "cuisine": "South Indian",
        "food_type": "Vegetarian",
        "price": 100,
        "ingredients": "Rice, Urad Dal, Lentils, Vegetables",
        "preparation_time": 20,
        "calories": 220,
        "availability": "Available",
        "allergens": "",
        "mood_tags": "Relaxed, Tired, Not Feeling Well",
        "health_tags": "Steamed, Fiber Source",
        "image": "idli_sambar.jpg",
        "recipe_id": 1005
    },

    {
        "food_id": 106,
        "food_name": "Grilled Chicken",
        "category": "Main Course",
        "cuisine": "Continental",
        "food_type": "Non-Vegetarian",
        "price": 320,
        "ingredients": "Chicken, Olive Oil, Pepper, Herbs",
        "preparation_time": 30,
        "calories": 350,
        "availability": "Available",
        "allergens": "",
        "mood_tags": "Energetic, Happy",
        "health_tags": "Protein Rich",
        "image": "grilled_chicken.jpg",
        "recipe_id": 1006
    },

    {
        "food_id": 107,
        "food_name": "Vegetable Soup",
        "category": "Starters",
        "cuisine": "Continental",
        "food_type": "Vegan",
        "price": 110,
        "ingredients": "Carrot, Beans, Cabbage, Vegetable Stock",
        "preparation_time": 15,
        "calories": 120,
        "availability": "Available",
        "allergens": "",
        "mood_tags": "Relaxed, Stressed, Not Feeling Well",
        "health_tags": "Light Meal, Vegetable Rich",
        "image": "vegetable_soup.jpg",
        "recipe_id": 1007
    },

    {
        "food_id": 108,
        "food_name": "Tomato Soup",
        "category": "Starters",
        "cuisine": "Continental",
        "food_type": "Vegetarian",
        "price": 100,
        "ingredients": "Tomato, Butter, Pepper, Herbs",
        "preparation_time": 15,
        "calories": 140,
        "availability": "Available",
        "allergens": "Milk",
        "mood_tags": "Relaxed, Sad, Comfort",
        "health_tags": "Light Meal",
        "image": "tomato_soup.jpg",
        "recipe_id": 1008
    },

    {
        "food_id": 109,
        "food_name": "Veg Hakka Noodles",
        "category": "Main Course",
        "cuisine": "Chinese",
        "food_type": "Vegetarian",
        "price": 180,
        "ingredients": "Noodles, Cabbage, Carrot, Capsicum, Soy Sauce",
        "preparation_time": 20,
        "calories": 330,
        "availability": "Available",
        "allergens": "Gluten, Soy",
        "mood_tags": "Happy, Comfort",
        "health_tags": "Vegetarian",
        "image": "veg_hakka_noodles.jpg",
        "recipe_id": 1009
    },

    {
        "food_id": 110,
        "food_name": "Chicken Fried Rice",
        "category": "Main Course",
        "cuisine": "Chinese",
        "food_type": "Non-Vegetarian",
        "price": 230,
        "ingredients": "Rice, Chicken, Egg, Vegetables, Soy Sauce",
        "preparation_time": 25,
        "calories": 430,
        "availability": "Available",
        "allergens": "Egg, Soy",
        "mood_tags": "Happy, Energetic",
        "health_tags": "Protein Source",
        "image": "chicken_fried_rice.jpg",
        "recipe_id": 1010
    },

    {
        "food_id": 111,
        "food_name": "Margherita Pizza",
        "category": "Main Course",
        "cuisine": "Italian",
        "food_type": "Vegetarian",
        "price": 280,
        "ingredients": "Pizza Dough, Tomato, Mozzarella, Basil",
        "preparation_time": 25,
        "calories": 450,
        "availability": "Available",
        "allergens": "Gluten, Milk",
        "mood_tags": "Happy, Sad, Comfort",
        "health_tags": "Vegetarian",
        "image": "margherita_pizza.jpg",
        "recipe_id": 1011
    },

    {
        "food_id": 112,
        "food_name": "Vegetable Salad",
        "category": "Healthy Food",
        "cuisine": "Continental",
        "food_type": "Vegan",
        "price": 150,
        "ingredients": "Lettuce, Cucumber, Tomato, Carrot, Olive Oil",
        "preparation_time": 10,
        "calories": 130,
        "availability": "Available",
        "allergens": "",
        "mood_tags": "Energetic, Relaxed",
        "health_tags": "Fiber Rich, Light Meal",
        "image": "vegetable_salad.jpg",
        "recipe_id": 1012
    },

    {
        "food_id": 113,
        "food_name": "Fruit Salad",
        "category": "Healthy Food",
        "cuisine": "International",
        "food_type": "Vegan",
        "price": 130,
        "ingredients": "Apple, Papaya, Banana, Pomegranate",
        "preparation_time": 10,
        "calories": 160,
        "availability": "Available",
        "allergens": "",
        "mood_tags": "Happy, Energetic, Relaxed",
        "health_tags": "Fiber Rich",
        "image": "fruit_salad.jpg",
        "recipe_id": 1013
    },

    {
        "food_id": 114,
        "food_name": "Oatmeal Bowl",
        "category": "Breakfast",
        "cuisine": "International",
        "food_type": "Vegetarian",
        "price": 140,
        "ingredients": "Oats, Milk, Banana, Nuts",
        "preparation_time": 10,
        "calories": 250,
        "availability": "Available",
        "allergens": "Milk, Nuts, Gluten (possible)",
        "mood_tags": "Tired, Energetic, Relaxed",
        "health_tags": "Fiber Rich",
        "image": "oatmeal_bowl.jpg",
        "recipe_id": 1014
    },

    {
        "food_id": 115,
        "food_name": "Fresh Lime Water",
        "category": "Beverages",
        "cuisine": "Indian",
        "food_type": "Vegan",
        "price": 60,
        "ingredients": "Lime, Water, Mint",
        "preparation_time": 5,
        "calories": 20,
        "availability": "Available",
        "allergens": "",
        "mood_tags": "Stressed, Tired, Energetic",
        "health_tags": "Refreshing",
        "image": "fresh_lime_water.jpg",
        "recipe_id": 1015
    },

    {
        "food_id": 116,
        "food_name": "Grilled Fish",
        "category": "Main Course",
        "cuisine": "Continental",
        "food_type": "Non-Vegetarian",
        "price": 350,
        "ingredients": "Fish, Lemon, Herbs, Olive Oil",
        "preparation_time": 25,
        "calories": 320,
        "availability": "Available",
        "allergens": "Fish",
        "mood_tags": "Energetic, Happy",
        "health_tags": "Protein Source",
        "image": "grilled_fish.jpg",
        "recipe_id": 1016
    },

    {
        "food_id": 117,
        "food_name": "Palak Paneer",
        "category": "Main Course",
        "cuisine": "Indian",
        "food_type": "Vegetarian",
        "price": 210,
        "ingredients": "Spinach, Paneer, Onion, Tomato, Spices",
        "preparation_time": 25,
        "calories": 290,
        "availability": "Available",
        "allergens": "Milk",
        "mood_tags": "Happy, Relaxed",
        "health_tags": "Vegetable Rich, Protein Source",
        "image": "palak_paneer.jpg",
        "recipe_id": 1017
    },

    {
        "food_id": 118,
        "food_name": "Veg Sandwich",
        "category": "Breakfast",
        "cuisine": "Continental",
        "food_type": "Vegetarian",
        "price": 100,
        "ingredients": "Bread, Cucumber, Tomato, Lettuce, Butter",
        "preparation_time": 10,
        "calories": 240,
        "availability": "Available",
        "allergens": "Gluten, Milk",
        "mood_tags": "Tired, Happy",
        "health_tags": "Light Meal",
        "image": "veg_sandwich.jpg",
        "recipe_id": 1018
    },

    {
        "food_id": 119,
        "food_name": "Chicken Sandwich",
        "category": "Breakfast",
        "cuisine": "Continental",
        "food_type": "Non-Vegetarian",
        "price": 160,
        "ingredients": "Bread, Chicken, Lettuce, Mayonnaise",
        "preparation_time": 15,
        "calories": 310,
        "availability": "Available",
        "allergens": "Gluten, Egg",
        "mood_tags": "Energetic, Happy",
        "health_tags": "Protein Source",
        "image": "chicken_sandwich.jpg",
        "recipe_id": 1019
    },

    {
        "food_id": 120,
        "food_name": "Chocolate Brownie",
        "category": "Desserts",
        "cuisine": "International",
        "food_type": "Vegetarian",
        "price": 120,
        "ingredients": "Chocolate, Flour, Butter, Sugar, Eggs",
        "preparation_time": 30,
        "calories": 350,
        "availability": "Available",
        "allergens": "Gluten, Milk, Egg",
        "mood_tags": "Happy, Sad, Comfort",
        "health_tags": "Dessert",
        "image": "chocolate_brownie.jpg",
        "recipe_id": 1020
    },

    {
        "food_id": 121,
        "food_name": "Moong Dal Khichdi",
        "category": "Healthy Food",
        "cuisine": "Indian",
        "food_type": "Vegetarian",
        "price": 150,
        "ingredients": "Rice, Moong Dal, Cumin, Turmeric",
        "preparation_time": 25,
        "calories": 260,
        "availability": "Available",
        "allergens": "",
        "mood_tags": "Relaxed, Not Feeling Well, Tired",
        "health_tags": "Soft Texture, Protein Source",
        "image": "moong_dal_khichdi.jpg",
        "recipe_id": 1021
    },

    {
        "food_id": 122,
        "food_name": "Chana Masala",
        "category": "Main Course",
        "cuisine": "Indian",
        "food_type": "Vegan",
        "price": 180,
        "ingredients": "Chickpeas, Tomato, Onion, Spices",
        "preparation_time": 25,
        "calories": 280,
        "availability": "Available",
        "allergens": "",
        "mood_tags": "Energetic, Happy",
        "health_tags": "Protein Rich, Fiber Rich",
        "image": "chana_masala.jpg",
        "recipe_id": 1022
    },

    {
        "food_id": 123,
        "food_name": "Paneer Tikka",
        "category": "Starters",
        "cuisine": "Indian",
        "food_type": "Vegetarian",
        "price": 220,
        "ingredients": "Paneer, Capsicum, Yogurt, Spices",
        "preparation_time": 25,
        "calories": 310,
        "availability": "Available",
        "allergens": "Milk",
        "mood_tags": "Happy, Comfort",
        "health_tags": "Protein Source",
        "image": "paneer_tikka.jpg",
        "recipe_id": 1023
    },

    {
        "food_id": 124,
        "food_name": "Chicken Soup",
        "category": "Starters",
        "cuisine": "Continental",
        "food_type": "Non-Vegetarian",
        "price": 140,
        "ingredients": "Chicken, Carrot, Pepper, Stock",
        "preparation_time": 20,
        "calories": 160,
        "availability": "Available",
        "allergens": "",
        "mood_tags": "Tired, Relaxed, Not Feeling Well",
        "health_tags": "Protein Source",
        "image": "chicken_soup.jpg",
        "recipe_id": 1024
    },

    {
        "food_id": 125,
        "food_name": "Greek Yogurt Bowl",
        "category": "Healthy Food",
        "cuisine": "International",
        "food_type": "Vegetarian",
        "price": 160,
        "ingredients": "Greek Yogurt, Berries, Seeds",
        "preparation_time": 5,
        "calories": 190,
        "availability": "Available",
        "allergens": "Milk",
        "mood_tags": "Energetic, Relaxed",
        "health_tags": "Protein Source",
        "image": "greek_yogurt_bowl.jpg",
        "recipe_id": 1025
    },

    {
        "food_id": 126,
        "food_name": "Mushroom Soup",
        "category": "Starters",
        "cuisine": "Continental",
        "food_type": "Vegetarian",
        "price": 130,
        "ingredients": "Mushroom, Milk, Pepper, Herbs",
        "preparation_time": 20,
        "calories": 170,
        "availability": "Available",
        "allergens": "Milk",
        "mood_tags": "Relaxed, Stressed",
        "health_tags": "Light Meal",
        "image": "mushroom_soup.jpg",
        "recipe_id": 1026
    },

    {
        "food_id": 127,
        "food_name": "Veg Momos",
        "category": "Starters",
        "cuisine": "Chinese",
        "food_type": "Vegetarian",
        "price": 120,
        "ingredients": "Flour, Cabbage, Carrot, Onion",
        "preparation_time": 20,
        "calories": 220,
        "availability": "Available",
        "allergens": "Gluten",
        "mood_tags": "Happy, Comfort",
        "health_tags": "Vegetable Rich",
        "image": "veg_momos.jpg",
        "recipe_id": 1027
    },

    {
        "food_id": 128,
        "food_name": "Egg Bhurji",
        "category": "Breakfast",
        "cuisine": "Indian",
        "food_type": "Non-Vegetarian",
        "price": 130,
        "ingredients": "Egg, Onion, Tomato, Spices",
        "preparation_time": 12,
        "calories": 240,
        "availability": "Available",
        "allergens": "Egg",
        "mood_tags": "Tired, Energetic",
        "health_tags": "Protein Rich",
        "image": "egg_bhurji.jpg",
        "recipe_id": 1028
    },

    {
        "food_id": 129,
        "food_name": "Grilled Vegetable Sandwich",
        "category": "Healthy Food",
        "cuisine": "Continental",
        "food_type": "Vegetarian",
        "price": 140,
        "ingredients": "Whole Wheat Bread, Vegetables, Olive Oil",
        "preparation_time": 15,
        "calories": 230,
        "availability": "Available",
        "allergens": "Gluten",
        "mood_tags": "Energetic, Relaxed",
        "health_tags": "Fiber Source",
        "image": "grilled_vegetable_sandwich.jpg",
        "recipe_id": 1029
    },

    {
        "food_id": 130,
        "food_name": "Fresh Watermelon Juice",
        "category": "Beverages",
        "cuisine": "International",
        "food_type": "Vegan",
        "price": 80,
        "ingredients": "Watermelon, Water, Mint",
        "preparation_time": 5,
        "calories": 75,
        "availability": "Available",
        "allergens": "",
        "mood_tags": "Happy, Tired, Relaxed",
        "health_tags": "Refreshing",
        "image": "watermelon_juice.jpg",
        "recipe_id": 1030
    }

]

# ------------------------------------------------------------
# 2. RECIPE DATASET
# ------------------------------------------------------------

recipe_data = [

    {
        "recipe_id": 1001,
        "food_name": "Paneer Butter Masala",
        "ingredients_quantity": "Paneer 200g; Tomato 150g; Onion 50g; Butter 20g; Cream 30ml; Spices 5g",
        "preparation_steps": "1. Cut paneer into cubes. 2. Prepare tomato and onion gravy. 3. Cook spices in butter. 4. Add paneer. 5. Add cream and simmer until cooked.",
        "preparation_time": 25,
        "cooking_time": 20,
        "servings": 2,
        "equipment": "Pan, Knife, Stove, Blender",
        "chef_tips": "Adjust cream and spices according to preference."
    },

    {
        "recipe_id": 1002,
        "food_name": "Vegetable Biryani",
        "ingredients_quantity": "Rice 200g; Carrot 50g; Beans 50g; Peas 40g; Onion 50g; Spices 10g",
        "preparation_steps": "1. Wash and soak rice. 2. Cook vegetables with spices. 3. Partially cook rice. 4. Layer rice and vegetables. 5. Cook covered until rice is done.",
        "preparation_time": 15,
        "cooking_time": 25,
        "servings": 2,
        "equipment": "Pot, Pan, Stove",
        "chef_tips": "Use long-grain rice for better texture."
    },

    {
        "recipe_id": 1003,
        "food_name": "Dal Tadka",
        "ingredients_quantity": "Yellow Lentils 150g; Tomato 50g; Onion 40g; Garlic 10g; Cumin 5g",
        "preparation_steps": "1. Wash lentils. 2. Pressure cook lentils until soft. 3. Prepare onion and tomato tempering. 4. Add cumin and garlic. 5. Mix with cooked dal.",
        "preparation_time": 10,
        "cooking_time": 20,
        "servings": 2,
        "equipment": "Pressure Cooker, Pan, Stove",
        "chef_tips": "Adjust consistency with water."
    },

    {
        "recipe_id": 1004,
        "food_name": "Masala Dosa",
        "ingredients_quantity": "Dosa Batter 250g; Potato 150g; Onion 40g; Mustard Seeds 5g; Curry Leaves 5g",
        "preparation_steps": "1. Prepare potato filling. 2. Heat dosa pan. 3. Spread batter thinly. 4. Cook until crisp. 5. Add potato filling and fold.",
        "preparation_time": 10,
        "cooking_time": 10,
        "servings": 2,
        "equipment": "Dosa Tawa, Spatula, Pan",
        "chef_tips": "Maintain medium heat for an evenly cooked dosa."
    },

    {
        "recipe_id": 1005,
        "food_name": "Idli Sambar",
        "ingredients_quantity": "Idli Batter 250g; Toor Dal 100g; Mixed Vegetables 100g; Tamarind 10g",
        "preparation_steps": "1. Pour batter into idli moulds. 2. Steam until cooked. 3. Cook dal. 4. Prepare vegetable sambar. 5. Serve idli with sambar.",
        "preparation_time": 10,
        "cooking_time": 15,
        "servings": 2,
        "equipment": "Idli Steamer, Pot, Stove",
        "chef_tips": "Serve fresh for the best texture."
    },

    {
        "recipe_id": 1006,
        "food_name": "Grilled Chicken",
        "ingredients_quantity": "Chicken 250g; Olive Oil 10ml; Pepper 5g; Herbs 5g; Lemon 10ml",
        "preparation_steps": "1. Clean chicken. 2. Marinate with herbs and seasoning. 3. Preheat grill. 4. Grill thoroughly. 5. Verify safe internal temperature before serving.",
        "preparation_time": 10,
        "cooking_time": 20,
        "servings": 2,
        "equipment": "Grill, Bowl, Tongs, Food Thermometer",
        "chef_tips": "Cook poultry to a safe internal temperature of 74°C."
    },

    {
        "recipe_id": 1007,
        "food_name": "Vegetable Soup",
        "ingredients_quantity": "Carrot 50g; Beans 50g; Cabbage 50g; Vegetable Stock 300ml",
        "preparation_steps": "1. Wash vegetables. 2. Chop into small pieces. 3. Heat vegetable stock. 4. Add vegetables. 5. Simmer until tender.",
        "preparation_time": 10,
        "cooking_time": 10,
        "servings": 2,
        "equipment": "Knife, Pot, Stove",
        "chef_tips": "Avoid overcooking vegetables."
    },

    {
        "recipe_id": 1008,
        "food_name": "Tomato Soup",
        "ingredients_quantity": "Tomato 200g; Butter 10g; Pepper 3g; Water 200ml",
        "preparation_steps": "1. Wash tomatoes. 2. Boil tomatoes. 3. Blend until smooth. 4. Heat with butter and seasoning. 5. Serve warm.",
        "preparation_time": 10,
        "cooking_time": 10,
        "servings": 2,
        "equipment": "Pot, Blender, Stove",
        "chef_tips": "Adjust seasoning according to preference."
    },

    {
        "recipe_id": 1009,
        "food_name": "Veg Hakka Noodles",
        "ingredients_quantity": "Noodles 200g; Cabbage 50g; Carrot 50g; Capsicum 40g; Soy Sauce 10ml",
        "preparation_steps": "1. Boil noodles. 2. Drain and cool. 3. Stir-fry vegetables. 4. Add noodles and soy sauce. 5. Toss and serve.",
        "preparation_time": 10,
        "cooking_time": 10,
        "servings": 2,
        "equipment": "Wok, Pot, Stove",
        "chef_tips": "Cook vegetables briefly to retain texture."
    },

    {
        "recipe_id": 1010,
        "food_name": "Chicken Fried Rice",
        "ingredients_quantity": "Rice 200g; Chicken 150g; Egg 1; Vegetables 80g; Soy Sauce 10ml",
        "preparation_steps": "1. Cook rice and cool safely. 2. Cook chicken completely. 3. Scramble egg. 4. Stir-fry vegetables. 5. Add rice, chicken and seasoning.",
        "preparation_time": 10,
        "cooking_time": 15,
        "servings": 2,
        "equipment": "Wok, Pan, Stove",
        "chef_tips": "Cook chicken thoroughly and handle cooked rice safely."
    },

    {
        "recipe_id": 1011,
        "food_name": "Margherita Pizza",
        "ingredients_quantity": "Pizza Dough 250g; Tomato Sauce 80g; Mozzarella 100g; Basil 5g",
        "preparation_steps": "1. Roll out dough. 2. Spread tomato sauce. 3. Add mozzarella. 4. Bake until crust is cooked. 5. Garnish with basil.",
        "preparation_time": 15,
        "cooking_time": 15,
        "servings": 2,
        "equipment": "Oven, Baking Tray, Rolling Pin",
        "chef_tips": "Preheat oven before baking."
    },

    {
        "recipe_id": 1012,
        "food_name": "Vegetable Salad",
        "ingredients_quantity": "Lettuce 50g; Cucumber 50g; Tomato 50g; Carrot 30g; Olive Oil 10ml",
        "preparation_steps": "1. Wash vegetables thoroughly. 2. Chop vegetables. 3. Mix ingredients. 4. Add olive oil. 5. Serve fresh.",
        "preparation_time": 10,
        "cooking_time": 0,
        "servings": 2,
        "equipment": "Knife, Bowl, Chopping Board",
        "chef_tips": "Use freshly washed vegetables."
    },

    {
        "recipe_id": 1013,
        "food_name": "Fruit Salad",
        "ingredients_quantity": "Apple 50g; Papaya 50g; Banana 50g; Pomegranate 30g",
        "preparation_steps": "1. Wash fruits. 2. Peel fruits where required. 3. Cut into pieces. 4. Mix gently. 5. Serve fresh.",
        "preparation_time": 10,
        "cooking_time": 0,
        "servings": 2,
        "equipment": "Knife, Bowl, Chopping Board",
        "chef_tips": "Cut fruits shortly before serving."
    },

    {
        "recipe_id": 1014,
        "food_name": "Oatmeal Bowl",
        "ingredients_quantity": "Oats 60g; Milk 150ml; Banana 50g; Nuts 10g",
        "preparation_steps": "1. Heat milk. 2. Add oats. 3. Cook until soft. 4. Add sliced banana. 5. Garnish with nuts.",
        "preparation_time": 5,
        "cooking_time": 5,
        "servings": 1,
        "equipment": "Saucepan, Spoon, Stove",
        "chef_tips": "Use water or a suitable milk alternative if preferred."
    },

    {
        "recipe_id": 1015,
        "food_name": "Fresh Lime Water",
        "ingredients_quantity": "Lime 1; Water 250ml; Mint 5g",
        "preparation_steps": "1. Wash lime and mint. 2. Squeeze lime. 3. Add water. 4. Add mint. 5. Stir and serve.",
        "preparation_time": 5,
        "cooking_time": 0,
        "servings": 1,
        "equipment": "Glass, Juicer, Spoon",
        "chef_tips": "Serve chilled if desired."
    },

    {
        "recipe_id": 1016,
        "food_name": "Grilled Fish",
        "ingredients_quantity": "Fish 250g; Lemon 10ml; Herbs 5g; Olive Oil 10ml",
        "preparation_steps": "1. Clean fish. 2. Marinate with lemon and herbs. 3. Preheat grill. 4. Grill thoroughly. 5. Verify safe cooking before serving.",
        "preparation_time": 10,
        "cooking_time": 15,
        "servings": 2,
        "equipment": "Grill, Bowl, Tongs",
        "chef_tips": "Check that fish is thoroughly cooked."
    },

    {
        "recipe_id": 1017,
        "food_name": "Palak Paneer",
        "ingredients_quantity": "Spinach 200g; Paneer 150g; Onion 50g; Tomato 50g; Spices 5g",
        "preparation_steps": "1. Wash spinach. 2. Blanch and blend spinach. 3. Prepare onion tomato gravy. 4. Add spinach and paneer. 5. Simmer.",
        "preparation_time": 15,
        "cooking_time": 15,
        "servings": 2,
        "equipment": "Pan, Blender, Stove",
        "chef_tips": "Avoid excessive cooking of spinach."
    },

    {
        "recipe_id": 1018,
        "food_name": "Veg Sandwich",
        "ingredients_quantity": "Bread 4 slices; Cucumber 50g; Tomato 40g; Lettuce 20g; Butter 10g",
        "preparation_steps": "1. Wash vegetables. 2. Slice vegetables. 3. Prepare bread. 4. Add vegetables and spread. 5. Grill or serve fresh.",
        "preparation_time": 10,
        "cooking_time": 5,
        "servings": 2,
        "equipment": "Knife, Grill, Chopping Board",
        "chef_tips": "Use whole-grain bread if available."
    },

    {
        "recipe_id": 1019,
        "food_name": "Chicken Sandwich",
        "ingredients_quantity": "Bread 4 slices; Chicken 100g; Lettuce 20g; Mayonnaise 20g",
        "preparation_steps": "1. Cook chicken completely. 2. Shred chicken. 3. Prepare bread. 4. Mix chicken with suitable spread. 5. Assemble sandwich.",
        "preparation_time": 10,
        "cooking_time": 10,
        "servings": 2,
        "equipment": "Pan, Knife, Chopping Board",
        "chef_tips": "Keep cooked chicken refrigerated until assembly."
    },

    {
        "recipe_id": 1020,
        "food_name": "Chocolate Brownie",
        "ingredients_quantity": "Chocolate 100g; Flour 80g; Butter 60g; Sugar 70g; Egg 1",
        "preparation_steps": "1. Melt chocolate and butter. 2. Mix sugar and egg. 3. Add flour. 4. Combine mixtures. 5. Bake until set.",
        "preparation_time": 10,
        "cooking_time": 25,
        "servings": 4,
        "equipment": "Oven, Bowl, Baking Tray",
        "chef_tips": "Allow brownies to cool before cutting."
    },

    {
        "recipe_id": 1021,
        "food_name": "Moong Dal Khichdi",
        "ingredients_quantity": "Rice 100g; Moong Dal 100g; Cumin 5g; Turmeric 3g",
        "preparation_steps": "1. Wash rice and dal. 2. Heat cumin. 3. Add rice, dal and turmeric. 4. Add water. 5. Pressure cook until soft.",
        "preparation_time": 10,
        "cooking_time": 15,
        "servings": 2,
        "equipment": "Pressure Cooker, Stove",
        "chef_tips": "Adjust water for a softer consistency."
    },

    {
        "recipe_id": 1022,
        "food_name": "Chana Masala",
        "ingredients_quantity": "Chickpeas 200g; Onion 50g; Tomato 80g; Spices 10g",
        "preparation_steps": "1. Soak chickpeas overnight. 2. Pressure cook until tender. 3. Prepare onion tomato gravy. 4. Add chickpeas. 5. Simmer with spices.",
        "preparation_time": 10,
        "cooking_time": 30,
        "servings": 2,
        "equipment": "Pressure Cooker, Pan, Stove",
        "chef_tips": "Use properly cooked chickpeas."
    },

    {
        "recipe_id": 1023,
        "food_name": "Paneer Tikka",
        "ingredients_quantity": "Paneer 200g; Yogurt 50g; Capsicum 50g; Spices 10g",
        "preparation_steps": "1. Cut paneer and capsicum. 2. Mix yogurt and spices. 3. Marinate paneer. 4. Skewer ingredients. 5. Grill until cooked.",
        "preparation_time": 15,
        "cooking_time": 10,
        "servings": 2,
        "equipment": "Grill, Bowl, Skewers",
        "chef_tips": "Use fresh marinade and refrigerate during marination."
    },

    {
        "recipe_id": 1024,
        "food_name": "Chicken Soup",
        "ingredients_quantity": "Chicken 100g; Carrot 50g; Pepper 3g; Stock 300ml",
        "preparation_steps": "1. Prepare chicken and vegetables. 2. Heat stock. 3. Add chicken. 4. Cook thoroughly. 5. Add vegetables and simmer.",
        "preparation_time": 10,
        "cooking_time": 20,
        "servings": 2,
        "equipment": "Pot, Knife, Stove",
        "chef_tips": "Ensure chicken reaches a safe internal temperature."
    },

    {
        "recipe_id": 1025,
        "food_name": "Greek Yogurt Bowl",
        "ingredients_quantity": "Greek Yogurt 150g; Berries 50g; Seeds 10g",
        "preparation_steps": "1. Add yogurt to bowl. 2. Wash berries. 3. Add berries. 4. Sprinkle seeds. 5. Serve chilled.",
        "preparation_time": 5,
        "cooking_time": 0,
        "servings": 1,
        "equipment": "Bowl, Spoon",
        "chef_tips": "Use fresh ingredients and check for seed allergies."
    },

    {
        "recipe_id": 1026,
        "food_name": "Mushroom Soup",
        "ingredients_quantity": "Mushroom 150g; Milk 100ml; Pepper 3g; Herbs 5g",
        "preparation_steps": "1. Wash and slice mushrooms. 2. Cook mushrooms. 3. Add milk. 4. Blend if desired. 5. Season and serve.",
        "preparation_time": 10,
        "cooking_time": 10,
        "servings": 2,
        "equipment": "Pan, Blender, Stove",
        "chef_tips": "Use fresh mushrooms."
    },

    {
        "recipe_id": 1027,
        "food_name": "Veg Momos",
        "ingredients_quantity": "Flour 150g; Cabbage 80g; Carrot 40g; Onion 30g",
        "preparation_steps": "1. Prepare dough. 2. Chop vegetables. 3. Prepare vegetable filling. 4. Fill and shape momos. 5. Steam until fully cooked.",
        "preparation_time": 15,
        "cooking_time": 10,
        "servings": 2,
        "equipment": "Steamer, Bowl, Rolling Pin",
        "chef_tips": "Seal the momos properly before steaming."
    },

    {
        "recipe_id": 1028,
        "food_name": "Egg Bhurji",
        "ingredients_quantity": "Eggs 2; Onion 40g; Tomato 40g; Spices 5g",
        "preparation_steps": "1. Chop onion and tomato. 2. Heat pan. 3. Cook vegetables. 4. Add beaten eggs. 5. Stir until eggs are fully cooked.",
        "preparation_time": 5,
        "cooking_time": 7,
        "servings": 1,
        "equipment": "Pan, Stove, Spatula",
        "chef_tips": "Cook eggs thoroughly."
    },

    {
        "recipe_id": 1029,
        "food_name": "Grilled Vegetable Sandwich",
        "ingredients_quantity": "Whole Wheat Bread 4 slices; Vegetables 100g; Olive Oil 10ml",
        "preparation_steps": "1. Wash and slice vegetables. 2. Prepare bread. 3. Add vegetables. 4. Brush with olive oil. 5. Grill until crisp.",
        "preparation_time": 10,
        "cooking_time": 5,
        "servings": 2,
        "equipment": "Grill, Knife, Chopping Board",
        "chef_tips": "Check bread ingredients for gluten."
    },

    {
        "recipe_id": 1030,
        "food_name": "Fresh Watermelon Juice",
        "ingredients_quantity": "Watermelon 250g; Water 50ml; Mint 5g",
        "preparation_steps": "1. Wash watermelon. 2. Remove seeds. 3. Cut into pieces. 4. Blend with water. 5. Serve fresh.",
        "preparation_time": 5,
        "cooking_time": 0,
        "servings": 1,
        "equipment": "Blender, Knife, Glass",
        "chef_tips": "Do not add extra sugar if not required."
    }

]

# ------------------------------------------------------------
# 3. NUTRITION DATASET
# ------------------------------------------------------------

nutrition_data = []

nutrition_values = [
    (101, 18, 24, 25),
    (102, 8, 65, 9),
    (103, 11, 25, 7),
    (104, 6, 45, 10),
    (105, 8, 40, 3),
    (106, 35, 2, 18),
    (107, 4, 18, 3),
    (108, 3, 20, 5),
    (109, 9, 55, 8),
    (110, 18, 58, 13),
    (111, 18, 48, 20),
    (112, 3, 15, 7),
    (113, 2, 38, 1),
    (114, 9, 38, 7),
    (115, 0, 5, 0),
    (116, 30, 2, 15),
    (117, 16, 12, 17),
    (118, 8, 35, 9),
    (119, 17, 35, 12),
    (120, 5, 40, 20),
    (121, 10, 42, 5),
    (122, 14, 42, 5),
    (123, 16, 10, 18),
    (124, 15, 8, 5),
    (125, 12, 20, 6),
    (126, 5, 15, 9),
    (127, 6, 35, 5),
    (128, 14, 3, 17),
    (129, 9, 38, 6),
    (130, 1, 19, 0)
]

for food_id, protein, carbs, fat in nutrition_values:

    food = next(
        item for item in menu_data
        if item["food_id"] == food_id
    )

    nutrition_data.append({

        "food_id": food_id,

        "food_name": food["food_name"],

        "calories": food["calories"],

        "protein_g": protein,

        "carbohydrates_g": carbs,

        "fat_g": fat,

        "fiber_g": 3,

        "sodium_mg": 250,

        "serving_size": "Approximate restaurant serving"

    })

# ------------------------------------------------------------
# SAVE ALL DATASETS
# ------------------------------------------------------------

menu_df = pd.DataFrame(menu_data)

recipe_df = pd.DataFrame(recipe_data)

nutrition_df = pd.DataFrame(nutrition_data)

menu_df.to_csv(
    "data/menu.csv",
    index=False,
    encoding="utf-8-sig"
)

recipe_df.to_csv(
    "data/recipes.csv",
    index=False,
    encoding="utf-8-sig"
)

nutrition_df.to_csv(
    "data/food_nutrition.csv",
    index=False,
    encoding="utf-8-sig"
)

# ------------------------------------------------------------
# VALIDATION
# ------------------------------------------------------------

print("\n==========================================")
print("SMART RESTAURANT DATASET GENERATION")
print("==========================================")

print(f"Total Food Items: {len(menu_df)}")

print(f"Total Recipes: {len(recipe_df)}")

print(f"Total Nutrition Records: {len(nutrition_df)}")

print("\nGenerated Files:")

print("1. data/menu.csv")

print("2. data/recipes.csv")

print("3. data/food_nutrition.csv")

print("\nDataset generation completed successfully!")

print("==========================================")