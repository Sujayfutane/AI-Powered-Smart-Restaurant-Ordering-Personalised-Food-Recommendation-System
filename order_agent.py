from database.db_manager import (
    create_order,
    get_orders,
    get_order_details,
    update_order_status
)


class OrderAgent:

    def __init__(self):

        self.agent_name = "Restaurant Order Management Agent"

    # -----------------------------------------
    # PLACE CUSTOMER ORDER
    # -----------------------------------------

    def place_order(
        self,
        customer_id,
        table_id,
        items,
        total_amount
    ):

        try:

            # Create order using supported parameters
            result = create_order(
                customer_id=customer_id,
                table_id=table_id,
                items=items
            )

            return {

                "success": True,

                "message": "Order submitted successfully.",

                "order_id": result,

                "total_amount": total_amount,

                "result": result

            }

        except Exception as error:

            return {

                "success": False,

                "order_id": None,

                "message": str(error)

            }

    # -----------------------------------------
    # TRACK CUSTOMER ORDER
    # -----------------------------------------

    def track_order(self, order_id):

        try:

            order = get_order_details(order_id)

            return {

                "success": True,

                "order": order

            }

        except Exception as error:

            return {

                "success": False,

                "message": str(error)

            }

    # -----------------------------------------
    # GET ALL ORDERS
    # -----------------------------------------

    def get_all_orders(self):

        try:

            return get_orders()

        except Exception as error:

            return {

                "success": False,

                "message": str(error)

            }

    # -----------------------------------------
    # UPDATE ORDER STATUS
    # -----------------------------------------

    def change_order_status(self, order_id, status):

        try:

            update_order_status(order_id, status)

            return {

                "success": True,

                "message": "Order status updated successfully."

            }

        except Exception as error:

            return {

                "success": False,

                "message": str(error)

            }