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

# 1. Create Ashwin Employee
try:
    employee_data = {
        "employee_id": "ashwin",
        "password": "pass", 
        "name": "Ashwin",
        "daily_goal_points": 0,
        "points_achieved_today": 0
    }
    
    data = supabase.table("app_employees").upsert(employee_data, on_conflict="employee_id").execute()
    
    if data.data:
        emp_uuid = data.data[0]['id']
        print(f"Ashwin Created. UUID: {emp_uuid}")
        
        # 2. Create 5 Orders totaling 90 points
        # Structure: Points pre-set, Status 'Pending' (so dispatcher doesn't recalc points, but DOES sum them for goal)
        orders = [
            {"points": 10, "name": "Order 1 (10pts)"},
            {"points": 20, "name": "Order 2 (20pts)"},
            {"points": 20, "name": "Order 3 (20pts)"},
            {"points": 20, "name": "Order 4 (20pts)"},
            {"points": 20, "name": "Order 5 (20pts)"},
        ]

        for o in orders:
            order_payload = {
                "driver_id": emp_uuid,
                "customer_name": o['name'],
                "address": "Test Lane, Tech City",
                "pickup_lat": 40.7128, "pickup_lon": -74.0060,
                "delivery_lat": 40.7150, "delivery_lon": -74.0080,
                "status": "Pending", # Important: Pending means assigned/ready, Gemini won't overwrite points.
                "wlp_points": o['points'],
                "explanation": "Manual test order for 90 goal.",
                "delivery_date": datetime.datetime.now().isoformat()
            }
            try:
                supabase.table("orders").insert(order_payload).execute()
                print(f"Inserted {o['name']}")
            except Exception as e:
                print(f"Error inserting order: {e}")
                
    else:
        print("Error: No data returned from upsert.")

except Exception as e:
    print(f"Error seeding employee: {e}")
