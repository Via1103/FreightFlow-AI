
from backend.services.gemini_extractor import extract_shipment_details

sample_document = """
Order ID: ORD105
Customer: ABC Logistics
Pickup Location: Indore
Delivery Location: Mumbai
Freight Type: Road
Quantity: 10 cartons
Pickup Date: 1 December 2026
"""

result = extract_shipment_details(sample_document)

print("Gemini extracted the following details:")
print(result)
