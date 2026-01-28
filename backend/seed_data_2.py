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

dummy_order_2 = {
    "customer_name": "Sarah Connor",
    "address": "742 Evergreen Terrace, Springfield",
    "phone_number": "555-0200",
    "delivery_date": datetime.datetime.now().isoformat(),
    "pickup_lat": 34.0522,  # LA
    "pickup_lon": -118.2437,
    "delivery_lat": 34.0522, 
    "delivery_lon": -118.2500, # Close by
    "status": "Processing",
    "payment_details": "Prepaid"
}

try:
    data = supabase.table("orders").insert(dummy_order_2).execute()
    print("Second dummy order inserted:")
    print(data.data)
except Exception as e:
    print(f"Error inserting order: {e}")
