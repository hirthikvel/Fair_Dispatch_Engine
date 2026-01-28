import os
import datetime
import uuid
from supabase import create_client, Client
from dotenv import load_dotenv

load_dotenv()

SUPABASE_URL = os.environ.get("SUPABASE_URL")
SUPABASE_KEY = os.environ.get("SUPABASE_SERVICE_ROLE_KEY")

if not SUPABASE_URL or not SUPABASE_KEY:
    print("Error: credentials not found.")
    exit(1)

supabase: Client = create_client(SUPABASE_URL, SUPABASE_KEY)

def seed_final():
    print("Seeding Final Real-World Test Data...")

    # 1. Get Employees
    emps = supabase.table("app_employees").select("*").in_("employee_id", ["2323", "ashwin"]).execute().data
    
    hirthik_id = None
    ashwin_id = None
    
    for e in emps:
        if e['employee_id'] == '2323':
            hirthik_id = e['id']
        elif e['employee_id'] == 'ashwin':
            ashwin_id = e['id']
            
    if not hirthik_id or not ashwin_id:
        print("Error: Could not find both employees. Ensure 2323 and ashwin exist.")
        return

    # 2. Define Orders
    # Hirthik: 30, 60, 10. Total 100.
    hirthik_orders = [
        {
            "points": 30, 
            "customer_name": "Tech Solutions Inc", 
            "address": "123 Innovation Dr, Tech Park, NY",
            "explanation": "High traffic zone, expedited delivery required. +15pts for rush hour.",
            "pickup_lat": 40.7580, "pickup_lon": -73.9855, # Times Square area
            "delivery_lat": 40.7484, "delivery_lon": -73.9857 # Empire State
        },
        {
            "points": 60, 
            "customer_name": "Global Logistics Hub", 
            "address": "456 Freight Rd, Industrial Area, NJ",
            "explanation": "Large cargo (Heavy Item). Long distance transport > 15km. Requires careful handling.",
            "pickup_lat": 40.7128, "pickup_lon": -74.0060, # NYC
            "delivery_lat": 40.6976, "delivery_lon": -74.1784 # Newark Airport area (farther)
        },
        {
            "points": 10, 
            "customer_name": "City Cafe", 
            "address": "789 Main St, Downtown, NY",
            "explanation": "Short distance < 2km. Standard delivery.",
            "pickup_lat": 40.7306, "pickup_lon": -73.9352,
            "delivery_lat": 40.7320, "delivery_lon": -73.9360
        }
    ]

    # Ashwin: 10, 10, 20. Total 40.
    ashwin_orders = [
        {
            "points": 10, 
            "customer_name": "Alice Wonderland", 
            "address": "101 Maple Ave, Suburbs, NY",
            "explanation": "Residential dropoff. Low traffic, easy parking.",
            "pickup_lat": 40.7812, "pickup_lon": -73.9665,
            "delivery_lat": 40.7900, "delivery_lon": -73.9700
        },
        {
            "points": 10, 
            "customer_name": "University Library", 
            "address": "202 Knowledge Way, Campus Dist, NY",
            "explanation": "Small package (Books). Standard speed.",
            "pickup_lat": 40.8075, "pickup_lon": -73.9626,
            "delivery_lat": 40.8090, "delivery_lon": -73.9640
        },
        {
            "points": 20, 
            "customer_name": "Metro Hospital", 
            "address": "303 Healing Blvd, Medical Zone, NY",
            "explanation": "Medical Supplies (Fragile). Priority Access required.",
            "pickup_lat": 40.7649, "pickup_lon": -73.9545,
            "delivery_lat": 40.7410, "delivery_lon": -73.9730
        }
    ]

    # 3. Insert and Calc Goals
    
    def insert_batch(orders, driver_id, driver_name):
        total_goal = 0
        for o in orders:
            payload = {
                "driver_id": driver_id,
                "customer_name": o['customer_name'],
                "address": o['address'],
                "pickup_lat": o['pickup_lat'], "pickup_lon": o['pickup_lon'],
                "delivery_lat": o['delivery_lat'], "delivery_lon": o['delivery_lon'],
                "status": "Pending",
                "wlp_points": o['points'],
                "explanation": o['explanation'],
                "delivery_date": datetime.datetime.now().isoformat()
            }
            supabase.table("orders").insert(payload).execute()
            total_goal += o['points']
            print(f"Inserted order for {driver_name}: {o['points']} pts")
            
        # Update Goal immediately
        supabase.table("app_employees").update({"daily_goal_points": total_goal}).eq("id", driver_id).execute()
        print(f"Updated {driver_name} Daily Goal to: {total_goal}")

    insert_batch(hirthik_orders, hirthik_id, "Hirthik")
    insert_batch(ashwin_orders, ashwin_id, "Ashwin")

    print("Success! Data Ready.")

if __name__ == "__main__":
    seed_final()
