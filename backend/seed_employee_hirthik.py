import os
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

# 1. Create Hirthik Employee
# We let Supabase generate the UUID, then we fetch it back to use for orders.
try:
    employee_data = {
        "employee_id": "2323",
        "password": "1234", # Simple plain text for MVP
        "name": "Hirthik",
        "daily_goal_points": 0,
        "points_achieved_today": 0
    }
    
    # Upsert based on employee_id unique constraint
    data = supabase.table("app_employees").upsert(employee_data, on_conflict="employee_id").execute()
    
    # Get the assigned UUID
    # Upsert returns the data
    if data.data:
        emp_uuid = data.data[0]['id']
        print(f"Hirthik Employee Created/Found. UUID: {emp_uuid}")
        
        # 2. Create Orders details for Hirthik
        orders = [
            {
                "driver_id": emp_uuid, # LINKED correctly now!
                "customer_name": "Test Order A (For Hirthik)",
                "address": "100 A Street, City A",
                "pickup_lat": 40.7128, "pickup_lon": -74.0060,
                "delivery_lat": 40.7150, "delivery_lon": -74.0080, # Short distance
                "status": "Processing",
                "delivery_date": datetime.datetime.now().isoformat()
            },
            {
                "driver_id": emp_uuid,
                "customer_name": "Test Order B (For Hirthik)",
                "address": "200 B Road, City B",
                "pickup_lat": 40.7128, "pickup_lon": -74.0060,
                "delivery_lat": 40.8000, "delivery_lon": -74.1000, # Medium distance
                "status": "Processing",
                "delivery_date": datetime.datetime.now().isoformat()
            },
            {
                "driver_id": emp_uuid,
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
                
    else:
        print("Error: No data returned from upsert.")

except Exception as e:
    print(f"Error seeding employee: {e}")
