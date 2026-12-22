import os
import inspect
from datetime import datetime
import streamlit as st
import pandas as pd

from database.db_manager import (
    setup_database,
    get_menu,
    get_restaurant_tables,
    add_customer,
    get_food_by_id
)

from agents.customer_agent import CustomerAgent
from agents.mood_agent import MoodAnalysisAgent
from agents.dietary_agent import DietaryAgent
from agents.recommendation_agent import FoodRecommendationAgent
from agents.recipe_agent import RecipeAgent
from agents.order_agent import OrderAgent


# ============================================================
# PAGE CONFIGURATION
# ============================================================

st.set_page_config(
    page_title="Smart Restaurant | AI Dining",
    page_icon="🍽️",
    layout="wide",
    initial_sidebar_state="expanded"
)


# ============================================================
# DATABASE INITIALIZATION
# ============================================================

@st.cache_resource
def initialize_app_database():
    setup_database()
    return True


initialize_app_database()


# ============================================================
# INITIALIZE AGENTS
# ============================================================

customer_agent = CustomerAgent()
mood_agent = MoodAnalysisAgent()
dietary_agent = DietaryAgent()
recommendation_agent = FoodRecommendationAgent()
recipe_agent = RecipeAgent()
order_agent = OrderAgent()


# ============================================================
# SESSION STATE
# ============================================================

DEFAULT_STATE = {
    "customer": None,
    "customer_id": None,
    "table_id": None,
    "table_number": None,
    "mood": "Just Hungry",
    "dietary_preferences": [],
    "health_preferences": [],
    "allergies": [],
    "cart": {},
    "selected_recipe": None,
    "recommendation_result": None,
    "registration_success": False,
    "main_navigation": "🏠 Welcome"
}

for key, value in DEFAULT_STATE.items():

    if key not in st.session_state:

        st.session_state[key] = value


# ============================================================
# CUSTOM STYLING
# ============================================================

def apply_custom_css():
    """Premium restaurant theme. Visible layout uses native Streamlit widgets."""
    st.markdown(
        """
        <style>
        @import url('https://fonts.googleapis.com/css2?family=DM+Sans:wght@400;500;600;700;800&family=Playfair+Display:wght@600;700;800&display=swap');
        html, body, [class*="css"] { font-family: 'DM Sans', sans-serif; }
        .stApp { background: #f5f7f4; }
        [data-testid="stHeader"] { background: rgba(245,247,244,.92); }
        [data-testid="stSidebar"] { background: linear-gradient(180deg,#102b26 0%,#16483b 58%,#1d604b 100%); }
        [data-testid="stSidebar"] * { color: #f7f5ed; }
        [data-testid="stSidebar"] [data-testid="stRadio"] label { padding: .65rem .8rem; border-radius: 12px; font-weight: 600; }
        [data-testid="stSidebar"] [data-testid="stRadio"] label:hover { background: rgba(255,255,255,.12); }
        .block-container { max-width: 1460px; padding-top: 1.35rem; padding-bottom: 2.5rem; }
        h1,h2,h3 { color: #183b32; letter-spacing: -.45px; }
        h1 { font-family: 'Playfair Display', Georgia, serif; }
        .stMarkdown p { color: #53665f; }
        .stButton > button { border-radius: 12px; border: 1px solid #d9e4dc; font-weight: 700; min-height: 2.75rem; transition: all .2s ease; }
        .stButton > button[kind="primary"] { background: linear-gradient(110deg,#174b3d,#237b5d); color: white; border: 0; }
        .stButton > button:hover { border-color: #b58b45; color: #174b3d; box-shadow: 0 6px 18px rgba(23,75,61,.12); transform: translateY(-1px); }
        div[data-testid="stMetric"] { background: #fff; border: 1px solid #e5e9e2; border-radius: 16px; padding: 15px 18px; box-shadow: 0 6px 22px rgba(30,55,43,.045); }
        div[data-testid="stVerticalBlockBorderWrapper"] { background: rgba(255,255,255,.94); border: 1px solid #e5e9e2; border-radius: 18px; box-shadow: 0 8px 26px rgba(28,54,42,.045); }
        div[data-testid="stExpander"] { border: 1px solid #e1e9e2; border-radius: 14px; background: white; }
        div[data-testid="stForm"] { background: white; border: 1px solid #e3eae3; border-radius: 16px; padding: 18px; }
        .brand-kicker { color: #b58b45; font-size: .75rem; font-weight: 800; letter-spacing: .22em; text-transform: uppercase; }
        .signature-note { color: #7b887f; font-size: .88rem; }
        .gold-line { height: 3px; width: 58px; background: linear-gradient(90deg,#b58b45,#e5c98c); border-radius: 8px; margin: .45rem 0 1rem; }
        [data-testid="stImage"] img { border-radius: 16px; }
        .stTextInput input, .stNumberInput input, .stSelectbox div[data-baseweb="select"] { border-radius: 10px; }
        hr { border-color: #e1e8e1; }
        [data-testid="stCaptionContainer"] p { color: #718078; }
        @media (max-width: 768px) { .block-container { padding-left: 1rem; padding-right: 1rem; } }
        </style>
        """,
        unsafe_allow_html=True
    )

apply_custom_css()


# ============================================================
# HELPER FUNCTIONS
# ============================================================

def safe_text(value, default=""):

    if pd.isna(value):
        return default

    return str(value)


def get_menu_data():

    try:

        menu = get_menu()

        if menu is None:
            return pd.DataFrame()

        if not isinstance(menu, pd.DataFrame):
            menu = pd.DataFrame(menu)

        return menu

    except Exception as error:

        st.error(f"Unable to load menu: {error}")

        return pd.DataFrame()


def get_table_data():

    try:

        tables = get_restaurant_tables()

        if tables is None:
            return pd.DataFrame()

        if not isinstance(tables, pd.DataFrame):
            tables = pd.DataFrame(tables)

        return tables

    except Exception as error:

        st.error(f"Unable to load restaurant tables: {error}")

        return pd.DataFrame()


def invoke_customer_function(function, values):

    """
    Maps customer information to the actual parameter names
    of the existing database function.
    """

    signature = inspect.signature(function)

    aliases = {
        "customer_name": [
            "customer_name",
            "name"
        ],
        "phone_number": [
            "phone_number",
            "phone",
            "mobile"
        ],
        "email": [
            "email",
            "email_address"
        ]
    }

    kwargs = {}

    for parameter_name, parameter in signature.parameters.items():

        if parameter_name in values:

            kwargs[parameter_name] = values[parameter_name]

            continue

        for key, possible_names in aliases.items():

            if parameter_name in possible_names:

                if key in values:

                    kwargs[parameter_name] = values[key]

                break

    return function(**kwargs)


def extract_customer_id(result):

    if isinstance(result, int):
        return result

    if isinstance(result, dict):

        for key in [
            "customer_id",
            "id"
        ]:

            if result.get(key) is not None:
                return result[key]

    if isinstance(result, pd.DataFrame):

        if not result.empty and "customer_id" in result.columns:
            return result.iloc[0]["customer_id"]

    if isinstance(result, (tuple, list)) and result:

        return result[0]

    return result


def save_customer_profile_to_csv(profile, customer_id):
    """Maintain a simple customer export file alongside the SQLite database."""
    data_folder = os.path.join(os.path.dirname(__file__), "data")
    os.makedirs(data_folder, exist_ok=True)
    csv_path = os.path.join(data_folder, "customer_profiles.csv")

    record = {
        "customer_id": customer_id,
        "customer_name": profile.get("customer_name", ""),
        "phone_number": profile.get("phone_number", ""),
        "email": profile.get("email", ""),
        "table_number": profile.get("table_number", ""),
        "created_at": datetime.now().strftime("%Y-%m-%d %H:%M:%S")
    }

    new_record = pd.DataFrame([record])
    if os.path.exists(csv_path):
        existing = pd.read_csv(csv_path)
        if "customer_id" in existing.columns:
            existing = existing[existing["customer_id"].astype(str) != str(customer_id)]
        updated = pd.concat([existing, new_record], ignore_index=True)
    else:
        updated = new_record

    updated.to_csv(csv_path, index=False)
    return csv_path


def get_cart_total(menu):

    total = 0

    for food_id, quantity in st.session_state.cart.items():

        food = menu[
            menu["food_id"] == food_id
        ]

        if not food.empty:

            price = float(food.iloc[0]["price"])

            total += price * quantity

    return total


def add_to_cart(food_id):

    current_quantity = st.session_state.cart.get(
        food_id,
        0
    )

    st.session_state.cart[food_id] = current_quantity + 1

    st.toast("Food added to your cart!", icon="🛒")


# Curated food photography. These are remote Unsplash image URLs;
# the menu and ordering system continue to work if an image cannot load.
FOOD_PHOTOGRAPHY = {
    "paneer": "https://images.unsplash.com/photo-1631452180519-c014fe946bc7?auto=format&fit=crop&w=1000&q=85",
    "biryani": "https://images.unsplash.com/photo-1563379091339-03246963d96c?auto=format&fit=crop&w=1000&q=85",
    "dosa": "https://images.unsplash.com/photo-1668236543090-82eba5ee5976?auto=format&fit=crop&w=1000&q=85",
    "salad": "https://images.unsplash.com/photo-1512621776951-a57141f2eefd?auto=format&fit=crop&w=1000&q=85",
    "pizza": "https://images.unsplash.com/photo-1579751626657-72bc17010498?auto=format&fit=crop&w=1000&q=85",
    "soup": "https://images.unsplash.com/photo-1547592180-85f173990554?auto=format&fit=crop&w=1000&q=85",
    "dessert": "https://images.unsplash.com/photo-1606313564200-e75d5e30476c?auto=format&fit=crop&w=1000&q=85",
    "chicken": "https://images.unsplash.com/photo-1532550907401-a500c9a57435?auto=format&fit=crop&w=1000&q=85",
    "default": "https://images.unsplash.com/photo-1546069901-ba9599a7e63c?auto=format&fit=crop&w=1000&q=85",
}

def get_food_image(food_name):
    name = str(food_name).lower()
    for keyword in ("paneer", "biryani", "dosa", "salad", "pizza", "soup", "brownie", "dessert", "chicken"):
        if keyword in name:
            key = "dessert" if keyword in ("brownie", "dessert") else keyword
            return FOOD_PHOTOGRAPHY[key]
    return FOOD_PHOTOGRAPHY["default"]


# ============================================================
# SIDEBAR
# ============================================================

with st.sidebar:
    st.markdown("# 🍽️")
    st.markdown("## SMART DINING")
    st.caption("THE ART OF PERSONALIZED DINING")
    st.markdown("**Taste Better. Eat Smarter.**")
    st.caption("✦ A memorable experience, one plate at a time")

    st.divider()

    navigation_options = [
        "🏠 Welcome",
        "👤 Customer Profile",
        "😊 Mood & Preferences",
        "🤖 AI Recommendations",
        "🍴 Digital Menu",
        "📖 Recipe Guide",
        "🛒 My Cart"
    ]

    if st.session_state.main_navigation not in navigation_options:
        st.session_state.main_navigation = "🏠 Welcome"

    page = st.radio(
        "NAVIGATION",
        navigation_options,
        index=navigation_options.index(st.session_state.main_navigation),
        label_visibility="collapsed"
    )

    st.divider()

    if st.session_state.customer:

        st.success(
            f"Welcome, {st.session_state.customer['customer_name']}"
        )

    else:

        st.info("Guest Customer")

    if st.session_state.table_number:

        st.caption(
            f"Table: {st.session_state.table_number}"
        )

    st.caption("Version 1.0.0")


# ============================================================
# GLOBAL APP HEADER
# ============================================================

header_left, header_mid, header_right = st.columns([3.7, 1.2, 1.2])
with header_left:
    st.markdown("### 🍃 THE SMART DINING EXPERIENCE")
    st.caption("Thoughtfully curated food • Personalised recommendations • Effortless ordering")
with header_mid:
    st.metric("Your Table", str(st.session_state.table_number or "Not selected"))
with header_right:
    st.metric("Cart Items", sum(st.session_state.cart.values()))
st.divider()


# ============================================================
# WELCOME PAGE
# ============================================================

if page == "🏠 Welcome":

    # Premium welcome panel built with native Streamlit components.
    with st.container(border=True):
        st.caption("✦ WELCOME TO A BETTER WAY TO DINE")
        hero_left, hero_right = st.columns([3.2, 1.15], vertical_alignment="center")
        with hero_left:
            st.markdown("# A dining experience\n# worth remembering.")
            st.markdown(
                "Discover thoughtfully selected dishes, personalised to your "
                "taste, mood and preferences. From the first selection to the "
                "last bite, enjoy a smoother, smarter restaurant experience."
            )
            st.markdown("**TASTE • DISCOVER • ENJOY**")
        with hero_right:
            st.markdown("# 🥂")
            st.markdown("### Made for moments")
            st.caption("Beautiful food. Thoughtful service. Memorable dining.")

    menu_for_stats = get_menu_data()
    table_stats = get_table_data()
    available_count = 0
    if not table_stats.empty and "status" in table_stats.columns:
        available_count = int(table_stats["status"].astype(str).str.lower().eq("available").sum())
    food_count = len(menu_for_stats)
    cart_count = sum(st.session_state.cart.values())

    m1, m2, m3 = st.columns(3)
    with m1:
        st.metric("🍴 Menu Creations", food_count, help="Dishes currently listed in the menu")
    with m2:
        st.metric("🪑 Tables Available", available_count, help="Tables currently marked available")
    with m3:
        st.metric("🛍️ Items in Your Cart", cart_count)

    st.markdown("## Signature selections")
    st.caption("A visual introduction to flavours guests love. Dish images are illustrative and can be replaced with your restaurant's own photography.")
    signature_candidates = [
        ("Paneer Butter Masala", "A rich, comforting North Indian classic.", "paneer", "Paneer Butter Masala"),
        ("Vegetable Biryani", "Fragrant rice layered with aromatic spices.", "biryani", "Vegetable Biryani"),
        ("Fresh Garden Salad", "A bright, fresh choice for a lighter meal.", "salad", "Vegetable Salad"),
    ]
    signature_cols = st.columns(3, gap="large")
    for idx, (dish_name, dish_desc, photo_key, menu_match) in enumerate(signature_candidates):
        with signature_cols[idx]:
            with st.container(border=True):
                st.image(FOOD_PHOTOGRAPHY[photo_key], use_container_width=True)
                st.markdown(f"### {dish_name}")
                st.caption(dish_desc)
                if not menu_for_stats.empty and "food_name" in menu_for_stats.columns:
                    matching = menu_for_stats[menu_for_stats["food_name"].astype(str).str.contains(menu_match, case=False, na=False)]
                    if not matching.empty:
                        signature_food = matching.iloc[0]
                        st.markdown(f"**₹{float(signature_food.get('price', 0)):.0f}**")
                        if st.button("Add signature dish", key=f"signature_{idx}", use_container_width=True):
                            add_to_cart(int(signature_food["food_id"]))
                    else:
                        st.markdown("**Chef's selection**")

    st.markdown("## Begin your dining experience")
    st.caption("Choose your table to get started. You can personalise your meal at any time.")

    col1, col2 = st.columns([1.15, 1], gap="large")
    with col1:
        with st.container(border=True):
            st.markdown("### 🪑 Find your table")
            st.write("Select the table where you are seated to connect your order to the right place.")
            tables = get_table_data()
            if not tables.empty and {"status", "table_number", "table_id"}.issubset(tables.columns):
                available_tables = tables[tables["status"].astype(str).str.lower().eq("available")]
                if available_tables.empty:
                    st.warning("No tables are currently marked available. Please ask a team member for assistance.")
                else:
                    table_options = {
                        str(row["table_number"]): row["table_id"]
                        for _, row in available_tables.iterrows()
                    }
                    option_labels = list(table_options.keys())
                    current_label = str(st.session_state.table_number) if st.session_state.table_number is not None else None
                    default_index = option_labels.index(current_label) if current_label in option_labels else 0
                    selected_table = st.selectbox("Choose your table", option_labels, index=default_index)
                    if st.button("Confirm My Table & Continue", type="primary", use_container_width=True):
                        st.session_state.table_number = selected_table
                        st.session_state.table_id = table_options[selected_table]
                        st.session_state.main_navigation = "👤 Customer Profile"
                        st.session_state.registration_success = False
                        st.toast(f"Table {selected_table} selected successfully.", icon="🪑")
                        st.rerun()
            else:
                st.warning("Restaurant table information is unavailable. Please contact staff.")

    with col2:
        with st.container(border=True):
            st.markdown("### ✨ More than just a menu")
            st.markdown("**🤖 Personalised picks**")
            st.caption("Discover dishes guided by your mood and preferences.")
            st.markdown("**🥗 Thoughtful choices**")
            st.caption("Explore dietary options and review ingredient information.")
            st.markdown("**👨‍🍳 A taste of the kitchen**")
            st.caption("Explore recipes, ingredients and preparation details.")
            st.markdown("**🛎️ Seamless ordering**")
            st.caption("Build your cart and send your order directly to the restaurant.")

    st.markdown("## Explore the experience")
    f1, f2, f3 = st.columns(3, gap="large")
    with f1:
        with st.container(border=True):
            st.markdown("### 🤖 Discover your match")
            st.write("Get dish suggestions based on the preferences you share.")
    with f2:
        with st.container(border=True):
            st.markdown("### 🍽️ Explore the menu")
            st.write("Browse dishes, ingredients, prices and preparation times.")
    with f3:
        with st.container(border=True):
            st.markdown("### 📖 Know every detail")
            st.write("Learn how dishes are prepared with our recipe guide.")


# ============================================================
# CUSTOMER PROFILE PAGE
# ============================================================

elif page == "👤 Customer Profile":

    st.markdown("## 👤 Let's create your dining profile")
    st.caption("Your table is selected. Add a few details so we can personalise your dining experience.")

    if st.session_state.table_number:
        st.info(f"🪑 Your selected table: **{st.session_state.table_number}**")
    else:
        st.warning("Please select your table first.")
        if st.button("Go to table selection", type="primary"):
            st.session_state.main_navigation = "🏠 Welcome"
            st.rerun()

    if st.session_state.registration_success and st.session_state.customer:
        st.success(f"🎉 Your profile has been created successfully, {st.session_state.customer.get('customer_name', 'Guest')}!")
        st.markdown("### Ready for the next step?")
        st.write("Let's discover your mood, dietary preferences and food choices.")
        if st.button("Continue to the next step →", type="primary", use_container_width=True):
            st.session_state.main_navigation = "😊 Mood & Preferences"
            st.rerun()
    else:
        with st.form("customer_registration", clear_on_submit=False):
            customer_name = st.text_input("Full Name", placeholder="Enter your name")
            phone_number = st.text_input("Mobile Number", placeholder="Enter your mobile number")
            email = st.text_input("Email Address (Optional)", placeholder="name@example.com")
            submitted = st.form_submit_button("Create My Profile", type="primary", use_container_width=True)

        if submitted:
            if not st.session_state.table_id:
                st.error("Please select and confirm your table before creating your profile.")
            elif not customer_name.strip():
                st.error("Please enter your name to continue.")
            else:
                try:
                    profile = customer_agent.create_customer_profile(
                        customer_name=customer_name.strip(),
                        phone_number=phone_number.strip(),
                        table_number=st.session_state.table_number
                    )
                    validation = customer_agent.validate_customer_profile(profile)

                    if not validation.get("valid", False):
                        st.error(validation.get("message", "Please check your profile details."))
                    else:
                        database_values = {
                            "customer_name": customer_name.strip(),
                            "phone_number": phone_number.strip(),
                            "email": email.strip()
                        }
                        customer_result = invoke_customer_function(add_customer, database_values)
                        customer_id = extract_customer_id(customer_result)

                        if customer_id is None:
                            st.error("Your profile could not be saved. Please check add_customer() in database/db_manager.py.")
                        else:
                            profile["customer_id"] = customer_id
                            profile["customer_name"] = customer_name.strip()
                            profile["phone_number"] = phone_number.strip()
                            profile["email"] = email.strip()
                            profile["table_number"] = st.session_state.table_number

                            st.session_state.customer = profile
                            st.session_state.customer_id = customer_id
                            st.session_state.registration_success = True

                            # SQLite remains the main database; this CSV is a convenient customer-data export.
                            csv_path = save_customer_profile_to_csv(profile, customer_id)
                            st.session_state.customer_csv_path = csv_path
                            st.rerun()

                except Exception as error:
                    st.error(f"Customer registration failed: {error}")


# MOOD AND PREFERENCE PAGE
# ============================================================

elif page == "😊 Mood & Preferences":

    st.markdown(
        '<div class="section-title">😊 Personalise Your Food Experience</div>',
        unsafe_allow_html=True
    )

    st.write(
        "Tell us about your preferences so our AI agents can "
        "find suitable menu options."
    )

    mood_options = [
        "Happy",
        "Sad",
        "Stressed",
        "Tired",
        "Energetic",
        "Relaxed",
        "Not Feeling Well",
        "Just Hungry"
    ]

    dietary_options = [
        "Vegetarian",
        "Non-Vegetarian",
        "Vegan",
        "Jain",
        "Gluten-Free",
        "Dairy-Free"
    ]

    health_options = [
        "Diabetes",
        "High Blood Pressure",
        "High Cholesterol",
        "Weight Management",
        "Gastric Sensitivity",
        "Heart Healthy Preference"
    ]

    allergy_options = [
        "Milk",
        "Dairy",
        "Gluten",
        "Peanuts",
        "Soy",
        "Eggs",
        "Fish",
        "Shellfish"
    ]

    col1, col2 = st.columns(2)

    with col1:

        st.markdown("### 😊 How are you feeling?")

        selected_mood = st.selectbox(
            "Select your mood",
            mood_options,
            index=mood_options.index(
                st.session_state.mood
            )
        )

        st.markdown("### 🥗 Dietary Preferences")

        selected_diet = st.multiselect(
            "Select dietary preferences",
            dietary_options,
            default=st.session_state.dietary_preferences
        )

    with col2:

        st.markdown("### ❤️ Health Preferences")

        selected_health = st.multiselect(
            "Select relevant preferences",
            health_options,
            default=st.session_state.health_preferences
        )

        st.markdown("### ⚠️ Food Allergies")

        selected_allergies = st.multiselect(
            "Select allergies",
            allergy_options,
            default=st.session_state.allergies
        )

    st.warning(
        "Health and dietary selections are used only for "
        "general preference filtering. They are not medical "
        "advice. Please confirm allergens and cross-contact "
        "risks with restaurant staff."
    )

    if st.button(
        "Save My Preferences",
        use_container_width=True
    ):

        st.session_state.mood = selected_mood

        st.session_state.dietary_preferences = selected_diet

        st.session_state.health_preferences = selected_health

        st.session_state.allergies = selected_allergies

        st.session_state.recommendation_result = None

        st.success(
            "Your preferences have been saved!"
        )

        st.rerun()


# ============================================================
# AI RECOMMENDATIONS PAGE
# ============================================================

elif page == "🤖 AI Recommendations":

    st.markdown(
        '<div class="section-title">🤖 AI Food Recommendations</div>',
        unsafe_allow_html=True
    )

    if not st.session_state.customer:

        st.warning(
            "Please register your customer profile first."
        )

    else:

        st.info(
            f"Your current mood: {st.session_state.mood}"
        )

        if st.button(
            "Generate My Recommendations",
            use_container_width=True
        ):

            menu = get_menu_data()

            if menu.empty:

                st.error("Menu data is unavailable.")

            else:

                with st.spinner(
                    "Our AI agents are analysing your preferences..."
                ):

                    result = recommendation_agent.recommend_food(

                        menu_df=menu,

                        mood=st.session_state.mood,

                        dietary_preferences=(
                            st.session_state.dietary_preferences
                        ),

                        health_preferences=(
                            st.session_state.health_preferences
                        ),

                        allergies=st.session_state.allergies,

                        top_n=8

                    )

                    st.session_state.recommendation_result = result

        result = st.session_state.recommendation_result

        if result:

            st.success(result["message"])

            recommendations = result["recommendations"]

            if not recommendations.empty:

                for _, food in recommendations.iterrows():

                    col1, col2, col3 = st.columns([1.1, 3.8, 1])

                    with col1:
                        st.image(get_food_image(food.get("food_name", "")), use_container_width=True)

                    with col2:

                        st.markdown(
                            f"""
                            <div class="food-card">

                            <h3>{safe_text(food.get('food_name'))}</h3>

                            <p>
                            {safe_text(food.get('category'))}
                            |
                            {safe_text(food.get('cuisine'))}
                            </p>

                            <div class="food-price">
                            ₹{float(food.get('price', 0)):.2f}
                            </div>

                            <p>
                            {safe_text(food.get('recommendation_reason'))}
                            </p>

                            </div>
                            """,
                            unsafe_allow_html=True
                        )

                    with col3:

                        st.write("")

                        st.write("")

                        food_id = int(food["food_id"])

                        if st.button(
                            "Add to Cart",
                            key=f"recommend_{food_id}"
                        ):

                            add_to_cart(food_id)

            else:

                st.warning(
                    "No matching dishes were found. "
                    "Please consult restaurant staff."
                )

            if result["warnings"]:

                with st.expander("Important Information"):

                    for warning in result["warnings"]:

                        st.warning(warning)


# ============================================================
# DIGITAL MENU PAGE
# ============================================================

elif page == "🍴 Digital Menu":

    st.markdown(
        '<div class="section-title">🍴 Explore Our Digital Menu</div>',
        unsafe_allow_html=True
    )

    menu = get_menu_data()

    if menu.empty:

        st.error("No menu items are available.")

    else:

        if "availability" in menu.columns:

            available = menu[
                menu["availability"]
                .astype(str)
                .str.lower()
                .isin(["yes", "available", "true", "1"])
            ]

        else:

            available = menu.copy()

        categories = ["All"] + sorted(
            available["category"]
            .dropna()
            .astype(str)
            .unique()
            .tolist()
        )

        selected_category = st.selectbox(
            "Select Food Category",
            categories
        )

        search = st.text_input(
            "Search for food"
        )

        display_menu = available.copy()

        if selected_category != "All":

            display_menu = display_menu[
                display_menu["category"]
                == selected_category
            ]

        if search:

            display_menu = display_menu[
                display_menu["food_name"]
                .astype(str)
                .str.contains(
                    search,
                    case=False,
                    na=False
                )
            ]

        st.caption(
            f"{len(display_menu)} food items available"
        )

        for _, food in display_menu.iterrows():

            col1, col2, col3 = st.columns([1.15, 3.2, 1])

            with col1:
                st.image(get_food_image(food.get("food_name", "")), use_container_width=True)

            with col2:

                st.markdown(
                    f"""
                    <div class="food-card">

                    <h3>{safe_text(food.get('food_name'))}</h3>

                    <p>
                    {safe_text(food.get('category'))}
                    |
                    {safe_text(food.get('cuisine'))}
                    </p>

                    <p>
                    Ingredients:
                    {safe_text(food.get('ingredients'), 'Not specified')}
                    </p>

                    <p>
                    Preparation Time:
                    {safe_text(food.get('preparation_time'), 'Not specified')}
                    </p>

                    <div class="food-price">
                    ₹{float(food.get('price', 0)):.2f}
                    </div>

                    </div>
                    """,
                    unsafe_allow_html=True
                )

            with col3:

                st.write("")

                food_id = int(food["food_id"])

                if st.button(
                    "Add +",
                    key=f"menu_add_{food_id}",
                    use_container_width=True
                ):

                    add_to_cart(food_id)

                if st.button(
                    "How to Prepare?",
                    key=f"recipe_{food_id}",
                    use_container_width=True
                ):

                    st.session_state.selected_recipe = food_id

                    st.rerun()


# ============================================================
# RECIPE GUIDE PAGE
# ============================================================

elif page == "📖 Recipe Guide":

    st.markdown(
        '<div class="section-title">📖 Food Recipe Guide</div>',
        unsafe_allow_html=True
    )

    menu = get_menu_data()

    if menu.empty:

        st.warning("Menu is unavailable.")

    else:

        food_options = {
            row["food_name"]: int(row["food_id"])
            for _, row in menu.iterrows()
        }

        selected_food = st.selectbox(
            "Choose a food item",
            list(food_options.keys())
        )

        if st.button(
            "View Recipe",
            use_container_width=True
        ):

            st.session_state.selected_recipe = food_options[
                selected_food
            ]

        food_id = st.session_state.selected_recipe

        if food_id is not None:

            with st.spinner("Loading recipe..."):

                recipe_result = recipe_agent.get_recipe_details(
                    food_id
                )

            if recipe_result["success"]:

                recipe = recipe_result["recipe"]

                st.success(
                    recipe.get("food_name", "Recipe Details")
                )

                col1, col2, col3 = st.columns(3)

                with col1:

                    st.metric(
                        "Preparation Time",
                        str(recipe.get("preparation_time", "N/A"))
                    )

                with col2:

                    st.metric(
                        "Cooking Time",
                        str(recipe.get("cooking_time", "N/A"))
                    )

                with col3:

                    st.metric(
                        "Servings",
                        str(recipe.get("servings", "N/A"))
                    )

                st.markdown("### 🥗 Ingredients")

                st.write(
                    recipe.get(
                        "ingredients_quantity",
                        "Ingredients unavailable."
                    )
                )

                st.markdown("### 👨‍🍳 Preparation Steps")

                steps = recipe.get(
                    "preparation_steps",
                    "Preparation steps unavailable."
                )

                st.write(steps)

                st.markdown("### 🍳 Equipment")

                st.write(
                    recipe.get(
                        "equipment",
                        "Not specified."
                    )
                )

                st.markdown("### ⭐ Chef Tips")

                st.info(
                    recipe.get(
                        "chef_tips",
                        "No additional tips available."
                    )
                )

                st.warning(
                    "Follow appropriate food hygiene and cooking "
                    "temperature practices. Confirm preparation "
                    "requirements with restaurant staff."
                )

            else:

                st.error(recipe_result["message"])


# ============================================================
# SHOPPING CART PAGE
# ============================================================

elif page == "🛒 My Cart":

    st.markdown(
        '<div class="section-title">🛒 Your Shopping Cart</div>',
        unsafe_allow_html=True
    )

    menu = get_menu_data()

    if not st.session_state.cart:

        st.info("Your cart is currently empty.")

    elif menu.empty:

        st.error("Unable to load menu information.")

    else:

        cart_total = 0

        for food_id, quantity in list(
            st.session_state.cart.items()
        ):

            food = menu[
                menu["food_id"] == food_id
            ]

            if food.empty:
                continue

            food = food.iloc[0]

            food_name = food["food_name"]

            price = float(food["price"])

            subtotal = price * quantity

            cart_total += subtotal

            col1, col2, col3 = st.columns([3, 1, 1])

            with col1:

                st.markdown(
                    f"**{food_name}**"
                )

                st.caption(
                    f"₹{price:.2f} per item"
                )

            with col2:

                new_quantity = st.number_input(
                    "Quantity",
                    min_value=0,
                    max_value=20,
                    value=int(quantity),
                    key=f"quantity_{food_id}"
                )

                if new_quantity != quantity:

                    if new_quantity == 0:

                        del st.session_state.cart[food_id]

                    else:

                        st.session_state.cart[
                            food_id
                        ] = new_quantity

                    st.rerun()

            with col3:

                st.write(
                    f"**₹{subtotal:.2f}**"
                )

                if st.button(
                    "Remove",
                    key=f"remove_{food_id}"
                ):

                    del st.session_state.cart[food_id]

                    st.rerun()

        st.divider()

        st.markdown(
            f"## Total Amount: ₹{cart_total:.2f}"
        )

        if not st.session_state.customer:

            st.warning(
                "Please register your customer profile before ordering."
            )

        elif not st.session_state.table_id:

            st.warning(
                "Please select your restaurant table first."
            )

        else:

            st.success(
                f"Ordering for Table {st.session_state.table_number}"
            )

            if st.button(
                "Place My Order",
                type="primary",
                use_container_width=True
            ):

                try:

                    order_items = []

                    for food_id, quantity in (
                        st.session_state.cart.items()
                    ):

                        food = menu[
                            menu["food_id"] == food_id
                        ]

                        if food.empty:
                            continue

                        price = float(
                            food.iloc[0]["price"]
                        )

                        order_items.append({

                            "food_id": int(food_id),

                            "quantity": int(quantity),

                            "price": price

                        })

                    if not order_items:

                        st.error(
                            "Your cart does not contain valid menu items."
                        )

                    else:

                        order_result = order_agent.place_order(

                            customer_id=st.session_state.customer_id,

                            table_id=st.session_state.table_id,

                            items=order_items,

                            total_amount=cart_total

                        )

                        if order_result["success"]:

                            st.balloons()

                            st.success(
                                "Your order has been placed successfully!"
                            )

                            st.write(order_result["result"])

                            st.session_state.cart = {}

                        else:

                            st.error(
                                order_result["message"]
                            )

                except Exception as error:

                    st.error(
                        f"Unable to place order: {error}"
                    )


# ============================================================
# FOOTER
# ============================================================

st.divider()
with st.container():
    foot1, foot2 = st.columns([2.2, 1])
    with foot1:
        st.markdown("### 🍽️ SMART DINING")
        st.caption("A thoughtful blend of hospitality, flavour and intelligent dining.")
    with foot2:
        st.caption("PERSONALISED DINING • SMART ORDERING")
        st.caption("© 2026 Smart Dining Restaurant | Version 1.0.0")
