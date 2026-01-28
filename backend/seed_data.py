import os
from supabase import create_client, Client
from dotenv import load_dotenv
import datetime

load_dotenv()

SUPABASE_URL = os.environ.get("SUPABASE_URL")
SUPABASE_KEY = os.environ.get("SUPABASE_SERVICE_ROLE_KEY")

if not SUPABASE_URL or not SUPABASE_KEY:
    print("Error: credentials not found.")
    exit(1)

supabase: Client = create_client(SUPABASE_URL, SUPABASE_KEY)

dummy_order = {
    "customer_name": "Test User",
    "address": "123 Main St, Springfield",
    "phone_number": "555-0199",
    "delivery_date": datetime.datetime.now().isoformat(),
    "pickup_lat": 40.7128,  # New York
    "pickup_lon": -74.0060,
    "delivery_lat": 40.7306, # Slightly away
    "delivery_lon": -73.9352,
    "status": "Processing",
    "payment_details": "COD"
}

try:
    data = supabase.table("orders").insert(dummy_order).execute()
    print("Dummy order inserted successfully:")
    print(data.data)
except Exception as e:
    print(f"Error inserting order: {e}")
