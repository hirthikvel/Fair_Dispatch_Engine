import os
import uuid
import datetime
from supabase import create_client, Client
from dotenv import load_dotenv

load_dotenv()

SUPABASE_URL = os.environ.get("SUPABASE_URL")
SUPABASE_KEY = os.environ.get("SUPABASE_SERVICE_ROLE_KEY")

if not SUPABASE_URL or not SUPABASE_KEY:
    print("Error: credentials not found.")
    exit(1)

supabase: Client = create_client(SUPABASE_URL, SUPABASE_KEY)

# 1. Create Hirthik Profile
# Generate a deterministic UUID for Hirthik based on name to avoid duplicates on re-runs if possible, 
# or just a random one. Let's use a random one but print it.
# Actually, if I want to reuse it, I should hardcode it or check name.
hirthik_id = "23232323-2323-2323-2323-232323232323" # Valid UUID pattern based on 2323

try:
    # Upsert Profile
    profile_data = {
        "id": hirthik_id,
        "name": "Hirthik (Emp: 2323)",
        "daily_goal_points": 0,
        "points_achieved_today": 0
    }
    # Note: This might fail if auth.users FK exists and no user with this ID exists.
    # Attempting insert.
    supabase.table("profiles").upsert(profile_data).execute()
    print(f"Profile Hirthik created/updated with ID: {hirthik_id}")
    
except Exception as e:
    print(f"Error creating profile (likely missing auth user): {e}")
    # Proceeding to try creating orders anyway, might fail if constraint exists.

# 2. Create 3 Test Orders (Without driver_id to avoid FK issues if profile creation failed)
# In a real app, these would be unassigned orders anyway.
orders = [
    {
        "customer_name": "Test Order A (For Hirthik)",
        "address": "100 A Street, City A",
        "pickup_lat": 40.7128, "pickup_lon": -74.0060,
        "delivery_lat": 40.7150, "delivery_lon": -74.0080, # Short distance
        "status": "Processing",
        "delivery_date": datetime.datetime.now().isoformat()
    },
    {
        "customer_name": "Test Order B (For Hirthik)",
        "address": "200 B Road, City B",
        "pickup_lat": 40.7128, "pickup_lon": -74.0060,
        "delivery_lat": 40.8000, "delivery_lon": -74.1000, # Medium distance
        "status": "Processing",
        "delivery_date": datetime.datetime.now().isoformat()
    },
    {
        "customer_name": "Test Order C (For Hirthik)",
        "address": "300 C Lane, City C",
        "pickup_lat": 40.7128, "pickup_lon": -74.0060,
        "delivery_lat": 40.9000, "delivery_lon": -74.2000, # Long distance
        "status": "Processing",
        "delivery_date": datetime.datetime.now().isoformat()
    }
]

for order in orders:
    try:
        supabase.table("orders").insert(order).execute()
        print(f"Inserted order for {order['customer_name']}")
    except Exception as e:
        print(f"Error inserting order: {e}")
