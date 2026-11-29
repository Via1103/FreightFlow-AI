import json

from backend.services.shipment_services import (
    create_shipment,
    add_shipment
)

#our temporary order storage
orders=[]

#sample customer order

sample_shipment={
    "order_id": "ORD-1002",
    "customer": "ABC Manufacturing",
    "pickup": "Chicago",
    "delivery": "Dallas",
    "freight_type": "Electronics",
    "quantity": 500,
    "pickup_date": "2026-11-28"
}

try:
    shipment=create_shipment(sample_shipment)

    add_shipment(shipment,orders)

    print("Shipment created successfully!")

    print(json.dumps(shipment, indent=4))

except ValueError as error:
    print("Error:", error)

try:
    add_shipment(shipment, orders)

except ValueError as error:
    print("Duplicate test:", error)