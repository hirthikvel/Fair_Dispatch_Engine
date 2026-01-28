import os
from supabase import create_client, Client
from dotenv import load_dotenv

load_dotenv()

SUPABASE_URL = os.environ.get("SUPABASE_URL")
SUPABASE_KEY = os.environ.get("SUPABASE_SERVICE_ROLE_KEY")

if not SUPABASE_URL or not SUPABASE_KEY:
    print("Error: credentials not found.")
    exit(1)

supabase: Client = create_client(SUPABASE_URL, SUPABASE_KEY)

try:
    response = supabase.table("orders").select("*").execute()
    print(f"Total Orders: {len(response.data)}")
    for order in response.data:
        print(f"ID: {order['id']} | Status: {order['status']} | WLP: {order['wlp_points']}")
except Exception as e:
    print(f"Error fetching orders: {e}")
