from datetime import datetime

REQUIRED_FIELDS=[
    "order_id",
    "customer",
    "pickup",
    "delivery",
    "freight_type",
    "quantity",
    "pickup_date"
]

def validate_shipment(shipment):

    errors=[]

    #check mandatory fields
    for field in REQUIRED_FIELDS:
        if field not in shipment or shipment[field] is None:
            errors.append(f"{field} is missing.")
        elif str(shipment[field]).strip()=="":
            errors.append(f"{field} cannot be empty.")

    #validate quantity
    try:
        quantity=int(shipment.get("quantity"))

        if quantity<=0:
            errors.append("Quantity must be greater than zero.")

    except(ValueError, TypeError):
        errors.append("Quantity must be a valid number.")

    #validate date format
    try:
        datetime.strptime(
            shipment.get("pickup_date",""),
            "%Y-%m-%d"
        )

    except(ValueError, TypeError):
        errors.append("Pickup date must follow YYYY-MM-DD format.")

    return errors



def create_shipment(shipment_data):

    errors = validate_shipment(shipment_data)

    if errors:
        raise ValueError(" | ".join(errors))

    shipment = {
        "order_id": shipment_data["order_id"].strip(),
        "customer": shipment_data["customer"].strip(),
        "pickup": shipment_data["pickup"].strip(),
        "delivery": shipment_data["delivery"].strip(),
        "freight_type": shipment_data["freight_type"].strip(),
        "quantity": int(shipment_data["quantity"]),
        "pickup_date": shipment_data["pickup_date"],
        "status": "Pending Approval"
    }

    return shipment

def add_shipment(shipment, orders):

    for existing_order in orders:

        if existing_order["order_id"] == shipment["order_id"]:
            raise ValueError("Duplicate order detected.")

    orders.append(shipment)

    return orders

