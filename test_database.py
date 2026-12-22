# ============================================================
# DATABASE VERIFICATION
# ============================================================

import sys
import os

sys.path.insert(
    0,
    os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
)

from database.db_manager import (
    setup_database,
    get_menu,
    get_all_recipes,
    get_restaurant_tables,
    get_dashboard_statistics
)


def test_database():

    setup_database()

    print("\n========== DATABASE TEST ==========")

    menu = get_menu()

    recipes = get_all_recipes()

    tables = get_restaurant_tables()

    stats = get_dashboard_statistics()

    print("\nMENU RECORDS:", len(menu))

    print("RECIPE RECORDS:", len(recipes))

    print("RESTAURANT TABLES:", len(tables))

    print("\nMENU PREVIEW:")

    print(
        menu[
            ["food_id", "food_name", "price"]
        ].head(10)
    )

    print("\nRESTAURANT TABLES:")

    print(tables.head())

    print("\nDASHBOARD STATISTICS:")

    print(stats)

    assert len(menu) == 30, "Menu count mismatch!"

    assert len(recipes) == 30, "Recipe count mismatch!"

    assert len(tables) == 20, "Table count mismatch!"

    print("\nALL DATABASE TESTS PASSED!")


if __name__ == "__main__":

    test_database()