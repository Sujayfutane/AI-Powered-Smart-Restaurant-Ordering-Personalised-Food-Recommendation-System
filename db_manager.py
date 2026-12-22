# ============================================================
# AI-POWERED SMART RESTAURANT ORDERING SYSTEM
# STEP 4: DATABASE MANAGEMENT SYSTEM
# File: database/db_manager.py
# ============================================================

import os
import sqlite3
import pandas as pd

from datetime import datetime
from contextlib import contextmanager


# ============================================================
# DATABASE CONFIGURATION
# ============================================================

BASE_DIR = os.path.dirname(
    os.path.dirname(os.path.abspath(__file__))
)

DATABASE_DIR = os.path.join(BASE_DIR, "database")

DATABASE_PATH = os.path.join(
    DATABASE_DIR,
    "restaurant.db"
)

DATA_DIR = os.path.join(BASE_DIR, "data")

MENU_FILE = os.path.join(DATA_DIR, "menu.csv")

RECIPE_FILE = os.path.join(DATA_DIR, "recipes.csv")

NUTRITION_FILE = os.path.join(
    DATA_DIR,
    "food_nutrition.csv"
)


# ============================================================
# CREATE DATABASE DIRECTORY
# ============================================================

os.makedirs(DATABASE_DIR, exist_ok=True)


# ============================================================
# DATABASE CONNECTION
# ============================================================

@contextmanager
def get_connection():

    connection = sqlite3.connect(
        DATABASE_PATH,
        timeout=30
    )

    connection.row_factory = sqlite3.Row

    try:

        connection.execute("PRAGMA foreign_keys = ON")

        yield connection

        connection.commit()

    except Exception:

        connection.rollback()

        raise

    finally:

        connection.close()


# ============================================================
# INITIALIZE DATABASE TABLES
# ============================================================

def initialize_database():

    with get_connection() as conn:

        cursor = conn.cursor()

        # ----------------------------------------------------
        # 1. CUSTOMERS TABLE
        # ----------------------------------------------------

        cursor.execute("""
            CREATE TABLE IF NOT EXISTS customers (

                customer_id INTEGER PRIMARY KEY AUTOINCREMENT,

                customer_name TEXT NOT NULL,

                phone_number TEXT,

                email TEXT,

                created_at TEXT DEFAULT CURRENT_TIMESTAMP

            )
        """)

        # ----------------------------------------------------
        # 2. RESTAURANT TABLES
        # ----------------------------------------------------

        cursor.execute("""
            CREATE TABLE IF NOT EXISTS restaurant_tables (

                table_id INTEGER PRIMARY KEY,

                table_number TEXT UNIQUE NOT NULL,

                capacity INTEGER DEFAULT 4,

                status TEXT DEFAULT 'Available'

            )
        """)

        # ----------------------------------------------------
        # 3. CUSTOMER SESSIONS
        # ----------------------------------------------------

        cursor.execute("""
            CREATE TABLE IF NOT EXISTS customer_sessions (

                session_id INTEGER PRIMARY KEY AUTOINCREMENT,

                customer_id INTEGER,

                table_id INTEGER,

                mood TEXT,

                dietary_preference TEXT,

                health_conditions TEXT,

                allergies TEXT,

                additional_preferences TEXT,

                session_start TEXT DEFAULT CURRENT_TIMESTAMP,

                session_status TEXT DEFAULT 'Active',

                FOREIGN KEY(customer_id)
                    REFERENCES customers(customer_id),

                FOREIGN KEY(table_id)
                    REFERENCES restaurant_tables(table_id)

            )
        """)

        # ----------------------------------------------------
        # 4. MENU ITEMS
        # ----------------------------------------------------

        cursor.execute("""
            CREATE TABLE IF NOT EXISTS menu_items (

                food_id INTEGER PRIMARY KEY,

                food_name TEXT NOT NULL,

                category TEXT,

                cuisine TEXT,

                food_type TEXT,

                price REAL NOT NULL,

                ingredients TEXT,

                preparation_time INTEGER,

                calories REAL,

                availability TEXT DEFAULT 'Available',

                allergens TEXT,

                mood_tags TEXT,

                health_tags TEXT,

                image TEXT,

                recipe_id INTEGER

            )
        """)

        # ----------------------------------------------------
        # 5. RECIPES
        # ----------------------------------------------------

        cursor.execute("""
            CREATE TABLE IF NOT EXISTS recipes (

                recipe_id INTEGER PRIMARY KEY,

                food_name TEXT NOT NULL,

                ingredients_quantity TEXT,

                preparation_steps TEXT,

                preparation_time INTEGER,

                cooking_time INTEGER,

                servings INTEGER,

                equipment TEXT,

                chef_tips TEXT

            )
        """)

        # ----------------------------------------------------
        # 6. FOOD NUTRITION
        # ----------------------------------------------------

        cursor.execute("""
            CREATE TABLE IF NOT EXISTS food_nutrition (

                food_id INTEGER PRIMARY KEY,

                food_name TEXT,

                calories REAL,

                protein_g REAL,

                carbohydrates_g REAL,

                fat_g REAL,

                fiber_g REAL,

                sodium_mg REAL,

                serving_size TEXT,

                FOREIGN KEY(food_id)
                    REFERENCES menu_items(food_id)

            )
        """)

        # ----------------------------------------------------
        # 7. ORDERS
        # ----------------------------------------------------

        cursor.execute("""
            CREATE TABLE IF NOT EXISTS orders (

                order_id INTEGER PRIMARY KEY AUTOINCREMENT,

                customer_id INTEGER,

                table_id INTEGER,

                session_id INTEGER,

                total_amount REAL DEFAULT 0,

                order_status TEXT DEFAULT 'Pending',

                payment_status TEXT DEFAULT 'Unpaid',

                payment_method TEXT,

                special_instructions TEXT,

                order_time TEXT DEFAULT CURRENT_TIMESTAMP,

                updated_at TEXT DEFAULT CURRENT_TIMESTAMP,

                FOREIGN KEY(customer_id)
                    REFERENCES customers(customer_id),

                FOREIGN KEY(table_id)
                    REFERENCES restaurant_tables(table_id),

                FOREIGN KEY(session_id)
                    REFERENCES customer_sessions(session_id)

            )
        """)

        # ----------------------------------------------------
        # 8. ORDER ITEMS
        # ----------------------------------------------------

        cursor.execute("""
            CREATE TABLE IF NOT EXISTS order_items (

                order_item_id INTEGER PRIMARY KEY AUTOINCREMENT,

                order_id INTEGER NOT NULL,

                food_id INTEGER NOT NULL,

                quantity INTEGER NOT NULL,

                unit_price REAL NOT NULL,

                subtotal REAL NOT NULL,

                item_instructions TEXT,

                FOREIGN KEY(order_id)
                    REFERENCES orders(order_id),

                FOREIGN KEY(food_id)
                    REFERENCES menu_items(food_id)

            )
        """)

        # ----------------------------------------------------
        # 9. CUSTOMER FEEDBACK
        # ----------------------------------------------------

        cursor.execute("""
            CREATE TABLE IF NOT EXISTS feedback (

                feedback_id INTEGER PRIMARY KEY AUTOINCREMENT,

                order_id INTEGER,

                customer_id INTEGER,

                rating INTEGER NOT NULL,

                comments TEXT,

                created_at TEXT DEFAULT CURRENT_TIMESTAMP,

                FOREIGN KEY(order_id)
                    REFERENCES orders(order_id),

                FOREIGN KEY(customer_id)
                    REFERENCES customers(customer_id)

            )
        """)

        # ----------------------------------------------------
        # INDEXES
        # ----------------------------------------------------

        cursor.execute("""
            CREATE INDEX IF NOT EXISTS idx_orders_status
            ON orders(order_status)
        """)

        cursor.execute("""
            CREATE INDEX IF NOT EXISTS idx_orders_table
            ON orders(table_id)
        """)

        cursor.execute("""
            CREATE INDEX IF NOT EXISTS idx_order_items_order
            ON order_items(order_id)
        """)

        cursor.execute("""
            CREATE INDEX IF NOT EXISTS idx_sessions_customer
            ON customer_sessions(customer_id)
        """)

        # ----------------------------------------------------
        # INITIALIZE RESTAURANT TABLES
        # ----------------------------------------------------

        for number in range(1, 21):

            cursor.execute("""
                INSERT OR IGNORE INTO restaurant_tables
                (table_id, table_number, capacity, status)

                VALUES (?, ?, ?, ?)
            """, (
                number,
                f"T{number:02d}",
                4,
                "Available"
            ))

    print("Database initialized successfully.")


# ============================================================
# LOAD CSV DATA INTO DATABASE
# ============================================================

def import_csv_datasets():

    with get_connection() as conn:

        # ----------------------------------------------------
        # MENU DATA
        # ----------------------------------------------------

        if os.path.exists(MENU_FILE):

            menu_df = pd.read_csv(MENU_FILE)

            menu_df = menu_df.where(
                pd.notna(menu_df),
                None
            )

            columns = [
                "food_id",
                "food_name",
                "category",
                "cuisine",
                "food_type",
                "price",
                "ingredients",
                "preparation_time",
                "calories",
                "availability",
                "allergens",
                "mood_tags",
                "health_tags",
                "image",
                "recipe_id"
            ]

            for column in columns:

                if column not in menu_df.columns:

                    menu_df[column] = None

            menu_df = menu_df[columns]

            menu_df.to_sql(
                "menu_items",
                conn,
                if_exists="append",
                index=False
            ) if conn.execute(
                "SELECT COUNT(*) FROM menu_items"
            ).fetchone()[0] == 0 else None

            print("Menu dataset imported.")

        else:

            print("Menu CSV not found.")

        # ----------------------------------------------------
        # RECIPE DATA
        # ----------------------------------------------------

        if os.path.exists(RECIPE_FILE):

            recipe_df = pd.read_csv(RECIPE_FILE)

            recipe_df = recipe_df.where(
                pd.notna(recipe_df),
                None
            )

            columns = [
                "recipe_id",
                "food_name",
                "ingredients_quantity",
                "preparation_steps",
                "preparation_time",
                "cooking_time",
                "servings",
                "equipment",
                "chef_tips"
            ]

            for column in columns:

                if column not in recipe_df.columns:

                    recipe_df[column] = None

            recipe_df = recipe_df[columns]

            recipe_df.to_sql(
                "recipes",
                conn,
                if_exists="append",
                index=False
            ) if conn.execute(
                "SELECT COUNT(*) FROM recipes"
            ).fetchone()[0] == 0 else None

            print("Recipe dataset imported.")

        else:

            print("Recipe CSV not found.")

        # ----------------------------------------------------
        # NUTRITION DATA
        # ----------------------------------------------------

        if os.path.exists(NUTRITION_FILE):

            nutrition_df = pd.read_csv(NUTRITION_FILE)

            nutrition_df = nutrition_df.where(
                pd.notna(nutrition_df),
                None
            )

            columns = [
                "food_id",
                "food_name",
                "calories",
                "protein_g",
                "carbohydrates_g",
                "fat_g",
                "fiber_g",
                "sodium_mg",
                "serving_size"
            ]

            for column in columns:

                if column not in nutrition_df.columns:

                    nutrition_df[column] = None

            nutrition_df = nutrition_df[columns]

            nutrition_df.to_sql(
                "food_nutrition",
                conn,
                if_exists="append",
                index=False
            ) if conn.execute(
                "SELECT COUNT(*) FROM food_nutrition"
            ).fetchone()[0] == 0 else None

            print("Nutrition dataset imported.")

        else:

            print("Nutrition CSV not found.")


# ============================================================
# CUSTOMER MANAGEMENT
# ============================================================

def add_customer(
    customer_name,
    phone_number=None,
    email=None
):

    if not customer_name or not customer_name.strip():

        raise ValueError("Customer name is required.")

    with get_connection() as conn:

        cursor = conn.cursor()

        cursor.execute("""
            INSERT INTO customers
            (customer_name, phone_number, email)

            VALUES (?, ?, ?)
        """, (
            customer_name.strip(),
            phone_number,
            email
        ))

        return cursor.lastrowid


def get_customers():

    with get_connection() as conn:

        return pd.read_sql_query(
            "SELECT * FROM customers ORDER BY customer_id DESC",
            conn
        )


# ============================================================
# TABLE MANAGEMENT
# ============================================================

def get_restaurant_tables():

    with get_connection() as conn:

        return pd.read_sql_query(
            "SELECT * FROM restaurant_tables ORDER BY table_id",
            conn
        )


def update_table_status(table_id, status):

    allowed_statuses = [
        "Available",
        "Occupied",
        "Reserved"
    ]

    if status not in allowed_statuses:

        raise ValueError("Invalid table status.")

    with get_connection() as conn:

        conn.execute("""
            UPDATE restaurant_tables

            SET status = ?

            WHERE table_id = ?
        """, (status, table_id))


# ============================================================
# CUSTOMER SESSION MANAGEMENT
# ============================================================

def create_customer_session(
    customer_id,
    table_id,
    mood,
    dietary_preference,
    health_conditions="",
    allergies="",
    additional_preferences=""
):

    with get_connection() as conn:

        cursor = conn.cursor()

        cursor.execute("""
            INSERT INTO customer_sessions (

                customer_id,
                table_id,
                mood,
                dietary_preference,
                health_conditions,
                allergies,
                additional_preferences

            )

            VALUES (?, ?, ?, ?, ?, ?, ?)

        """, (
            customer_id,
            table_id,
            mood,
            dietary_preference,
            health_conditions,
            allergies,
            additional_preferences
        ))

        return cursor.lastrowid


# ============================================================
# MENU MANAGEMENT
# ============================================================

def get_menu():

    with get_connection() as conn:

        return pd.read_sql_query(
            """
            SELECT *
            FROM menu_items
            ORDER BY food_name
            """,
            conn
        )


def get_available_menu():

    with get_connection() as conn:

        return pd.read_sql_query(
            """
            SELECT *
            FROM menu_items
            WHERE availability = 'Available'
            ORDER BY category, food_name
            """,
            conn
        )


def get_food_by_id(food_id):

    with get_connection() as conn:

        result = conn.execute("""
            SELECT *
            FROM menu_items
            WHERE food_id = ?
        """, (food_id,)).fetchone()

        return dict(result) if result else None


def update_food_availability(food_id, availability):

    if availability not in ["Available", "Unavailable"]:

        raise ValueError("Invalid availability status.")

    with get_connection() as conn:

        conn.execute("""
            UPDATE menu_items
            SET availability = ?
            WHERE food_id = ?
        """, (availability, food_id))


# ============================================================
# RECIPE MANAGEMENT
# ============================================================

def get_recipe(food_id):

    with get_connection() as conn:

        result = conn.execute("""
            SELECT
                r.*

            FROM recipes r

            INNER JOIN menu_items m

                ON r.recipe_id = m.recipe_id

            WHERE m.food_id = ?

        """, (food_id,)).fetchone()

        return dict(result) if result else None


def get_all_recipes():

    with get_connection() as conn:

        return pd.read_sql_query(
            "SELECT * FROM recipes ORDER BY food_name",
            conn
        )


# ============================================================
# NUTRITION MANAGEMENT
# ============================================================

def get_food_nutrition(food_id):

    with get_connection() as conn:

        result = conn.execute("""
            SELECT *
            FROM food_nutrition
            WHERE food_id = ?
        """, (food_id,)).fetchone()

        return dict(result) if result else None


# ============================================================
# ORDER MANAGEMENT
# ============================================================

def create_order(
    customer_id,
    table_id,
    items,
    session_id=None,
    special_instructions="",
    total_amount=None
):

    if not items:

        raise ValueError("Order cannot be empty.")

    with get_connection() as conn:

        table = conn.execute("""
            SELECT table_id
            FROM restaurant_tables
            WHERE table_id = ?
        """, (table_id,)).fetchone()

        if not table:

            raise ValueError("Invalid restaurant table.")

        if customer_id is not None:

            customer = conn.execute("""
                SELECT customer_id
                FROM customers
                WHERE customer_id = ?
            """, (customer_id,)).fetchone()

            if not customer:

                raise ValueError("Customer not found.")

        if session_id is not None:

            session = conn.execute("""
                SELECT session_id
                FROM customer_sessions
                WHERE session_id = ?
                AND table_id = ?
            """, (session_id, table_id)).fetchone()

            if not session:

                raise ValueError("Invalid customer session.")

        # Recalculate the order total using the current database menu prices.
        # total_amount is accepted for compatibility with OrderAgent, but the
        # client-provided value is not trusted as the source of truth.
        total_amount = 0.0

        validated_items = []

        for item in items:

            food_id = int(item["food_id"])

            quantity = int(item["quantity"])

            if quantity <= 0:

                raise ValueError("Quantity must be greater than zero.")

            food = conn.execute("""
                SELECT food_id, price, availability
                FROM menu_items
                WHERE food_id = ?
            """, (food_id,)).fetchone()

            if not food:

                raise ValueError(
                    f"Food item {food_id} does not exist."
                )

            if food["availability"] != "Available":

                raise ValueError(
                    f"Food item {food_id} is unavailable."
                )

            unit_price = float(food["price"])

            subtotal = unit_price * quantity

            total_amount += subtotal

            validated_items.append({

                "food_id": food_id,

                "quantity": quantity,

                "unit_price": unit_price,

                "subtotal": subtotal

            })

        cursor = conn.cursor()

        cursor.execute("""
            INSERT INTO orders (

                customer_id,
                table_id,
                session_id,
                total_amount,
                order_status,
                payment_status,
                special_instructions

            )

            VALUES (?, ?, ?, ?, ?, ?, ?)

        """, (
            customer_id,
            table_id,
            session_id,
            total_amount,
            "Pending",
            "Unpaid",
            special_instructions
        ))

        order_id = cursor.lastrowid

        for item in validated_items:

            cursor.execute("""
                INSERT INTO order_items (

                    order_id,
                    food_id,
                    quantity,
                    unit_price,
                    subtotal

                )

                VALUES (?, ?, ?, ?, ?)

            """, (
                order_id,
                item["food_id"],
                item["quantity"],
                item["unit_price"],
                item["subtotal"]
            ))

        return order_id


def get_orders():

    with get_connection() as conn:

        return pd.read_sql_query("""
            SELECT

                o.order_id,
                o.customer_id,
                c.customer_name,
                rt.table_number,
                o.total_amount,
                o.order_status,
                o.payment_status,
                o.payment_method,
                o.order_time

            FROM orders o

            LEFT JOIN customers c

                ON o.customer_id = c.customer_id

            LEFT JOIN restaurant_tables rt

                ON o.table_id = rt.table_id

            ORDER BY o.order_id DESC

        """, conn)


def get_order_details(order_id):

    with get_connection() as conn:

        return pd.read_sql_query("""
            SELECT

                oi.order_item_id,
                oi.order_id,
                m.food_name,
                oi.quantity,
                oi.unit_price,
                oi.subtotal,
                oi.item_instructions

            FROM order_items oi

            JOIN menu_items m

                ON oi.food_id = m.food_id

            WHERE oi.order_id = ?

        """, conn, params=(order_id,))


def update_order_status(order_id, status):

    allowed_statuses = [
        "Pending",
        "Accepted",
        "Preparing",
        "Ready",
        "Served",
        "Cancelled"
    ]

    if status not in allowed_statuses:

        raise ValueError("Invalid order status.")

    with get_connection() as conn:

        conn.execute("""
            UPDATE orders

            SET
                order_status = ?,
                updated_at = CURRENT_TIMESTAMP

            WHERE order_id = ?
        """, (status, order_id))


def update_payment_status(
    order_id,
    payment_status,
    payment_method=None
):

    allowed_statuses = [
        "Unpaid",
        "Paid",
        "Refunded"
    ]

    if payment_status not in allowed_statuses:

        raise ValueError("Invalid payment status.")

    with get_connection() as conn:

        conn.execute("""
            UPDATE orders

            SET
                payment_status = ?,
                payment_method = ?,
                updated_at = CURRENT_TIMESTAMP

            WHERE order_id = ?
        """, (
            payment_status,
            payment_method,
            order_id
        ))


# ============================================================
# CUSTOMER FEEDBACK
# ============================================================

def add_feedback(
    order_id,
    customer_id,
    rating,
    comments=""
):

    rating = int(rating)

    if rating < 1 or rating > 5:

        raise ValueError("Rating must be between 1 and 5.")

    with get_connection() as conn:

        cursor = conn.cursor()

        cursor.execute("""
            SELECT order_id, customer_id
            FROM orders
            WHERE order_id = ?
            AND customer_id = ?
        """, (order_id, customer_id))

        order = cursor.fetchone()

        if not order:

            raise ValueError("Order does not belong to this customer.")

        cursor.execute("""
            INSERT INTO feedback (

                order_id,
                customer_id,
                rating,
                comments

            )

            VALUES (?, ?, ?, ?)

        """, (
            order_id,
            customer_id,
            rating,
            comments
        ))

        return cursor.lastrowid


def get_feedback():

    with get_connection() as conn:

        return pd.read_sql_query("""
            SELECT

                f.feedback_id,
                f.order_id,
                c.customer_name,
                f.rating,
                f.comments,
                f.created_at

            FROM feedback f

            LEFT JOIN customers c

                ON f.customer_id = c.customer_id

            ORDER BY f.feedback_id DESC

        """, conn)


# ============================================================
# DASHBOARD ANALYTICS
# ============================================================

def get_dashboard_statistics():

    with get_connection() as conn:

        cursor = conn.cursor()

        total_customers = cursor.execute("""
            SELECT COUNT(*)
            FROM customers
        """).fetchone()[0]

        total_orders = cursor.execute("""
            SELECT COUNT(*)
            FROM orders
        """).fetchone()[0]

        total_revenue = cursor.execute("""
            SELECT COALESCE(SUM(total_amount), 0)
            FROM orders
            WHERE payment_status = 'Paid'
        """).fetchone()[0]

        pending_orders = cursor.execute("""
            SELECT COUNT(*)
            FROM orders
            WHERE order_status IN ('Pending', 'Accepted', 'Preparing')
        """).fetchone()[0]

        completed_orders = cursor.execute("""
            SELECT COUNT(*)
            FROM orders
            WHERE order_status = 'Served'
        """).fetchone()[0]

        available_food = cursor.execute("""
            SELECT COUNT(*)
            FROM menu_items
            WHERE availability = 'Available'
        """).fetchone()[0]

        average_rating = cursor.execute("""
            SELECT AVG(rating)
            FROM feedback
        """).fetchone()[0]

        return {

            "total_customers": total_customers,

            "total_orders": total_orders,

            "total_revenue": float(total_revenue),

            "pending_orders": pending_orders,

            "completed_orders": completed_orders,

            "available_food": available_food,

            "average_rating": round(
                average_rating or 0,
                2
            )

        }


# ============================================================
# DATABASE INITIALIZATION FUNCTION
# ============================================================

def setup_database():

    initialize_database()

    import_csv_datasets()

    print("\n====================================")

    print("SMART RESTAURANT DATABASE READY")

    print("====================================")

    print(f"Database Location: {DATABASE_PATH}")

    print("====================================")


# ============================================================
# RUN DIRECTLY
# ============================================================

if __name__ == "__main__":

    setup_database()

    print("\nDatabase statistics:")

    print(get_dashboard_statistics())

    print("\nAvailable menu items:")

    print(get_available_menu().head())

    print("\nDatabase setup completed successfully.")