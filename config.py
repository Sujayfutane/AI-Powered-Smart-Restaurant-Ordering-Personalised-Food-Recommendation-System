# ============================================================
# AI POWERED SMART RESTAURANT ORDERING SYSTEM
# Application Configuration
# ============================================================

import os

# ------------------------------------------------------------
# APPLICATION DETAILS
# ------------------------------------------------------------

APP_NAME = "AI SMART RESTAURANT"

APP_TITLE = (
    "AI-Powered Smart Restaurant Ordering "
    "& Personalised Food Recommendation System"
)

APP_VERSION = "1.0.0"

RESTAURANT_NAME = "Smart Dining Restaurant"

RESTAURANT_TAGLINE = "Taste Better. Eat Smarter."

# ------------------------------------------------------------
# DATABASE CONFIGURATION
# ------------------------------------------------------------

DATABASE_FOLDER = "database"

DATABASE_NAME = "restaurant.db"

DATABASE_PATH = os.path.join(
    DATABASE_FOLDER,
    DATABASE_NAME
)

# ------------------------------------------------------------
# DATA CONFIGURATION
# ------------------------------------------------------------

DATA_FOLDER = "data"

MENU_FILE = os.path.join(
    DATA_FOLDER,
    "menu.csv"
)

RECIPE_FILE = os.path.join(
    DATA_FOLDER,
    "recipes.csv"
)

NUTRITION_FILE = os.path.join(
    DATA_FOLDER,
    "food_nutrition.csv"
)

# ------------------------------------------------------------
# ASSETS
# ------------------------------------------------------------

ASSETS_FOLDER = "assets"

IMAGE_FOLDER = os.path.join(
    ASSETS_FOLDER,
    "images"
)

LOGO_FOLDER = os.path.join(
    ASSETS_FOLDER,
    "logo"
)

# ------------------------------------------------------------
# RESTAURANT SETTINGS
# ------------------------------------------------------------

DEFAULT_TABLE_NUMBER = 1

TOTAL_TABLES = 20

CURRENCY = "₹"

CURRENCY_CODE = "INR"

# ------------------------------------------------------------
# CUSTOMER MOOD OPTIONS
# ------------------------------------------------------------

MOOD_OPTIONS = [
    "Happy",
    "Sad",
    "Stressed",
    "Tired",
    "Energetic",
    "Relaxed",
    "Not Feeling Well",
    "Just Hungry"
]

# ------------------------------------------------------------
# DIETARY PREFERENCES
# ------------------------------------------------------------

DIETARY_OPTIONS = [
    "Vegetarian",
    "Non-Vegetarian",
    "Vegan",
    "Jain",
    "Gluten-Free",
    "Dairy-Free",
    "No Specific Preference"
]

# ------------------------------------------------------------
# HEALTH CONDITIONS
# ------------------------------------------------------------

HEALTH_OPTIONS = [
    "Diabetes",
    "High Blood Pressure",
    "High Cholesterol",
    "Weight Management",
    "Gastric Sensitivity",
    "Heart Healthy Preference",
    "No Specific Health Restriction"
]

# ------------------------------------------------------------
# FOOD CATEGORIES
# ------------------------------------------------------------

FOOD_CATEGORIES = [
    "All",
    "Breakfast",
    "Starters",
    "Main Course",
    "Indian",
    "Chinese",
    "Italian",
    "Healthy Food",
    "Desserts",
    "Beverages"
]

# ------------------------------------------------------------
# ORDER STATUS
# ------------------------------------------------------------

ORDER_STATUSES = [
    "Pending",
    "Accepted",
    "Preparing",
    "Ready",
    "Served",
    "Cancelled"
]

# ------------------------------------------------------------
# AI CONFIGURATION
# ------------------------------------------------------------

AI_MODEL = "gpt-6"

AI_ENABLED = False

# API key will be loaded from environment variables
OPENAI_API_KEY = os.getenv("OPENAI_API_KEY", "")

if OPENAI_API_KEY:
    AI_ENABLED = True

# ------------------------------------------------------------
# APPLICATION THEME
# ------------------------------------------------------------

PRIMARY_COLOR = "#E67E22"

SECONDARY_COLOR = "#1E293B"

BACKGROUND_COLOR = "#F8FAFC"

TEXT_COLOR = "#1E293B"

SUCCESS_COLOR = "#16A34A"

WARNING_COLOR = "#F59E0B"

DANGER_COLOR = "#DC2626"