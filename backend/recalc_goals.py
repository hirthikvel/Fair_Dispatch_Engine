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

def recalc_goals():
    print("Recalculating Daily Goals for ALL Drivers...")
    
    # 1. Fetch all employees
    employees = supabase.table("app_employees").select("id, name").execute().data
    
    if not employees:
        print("No employees found.")
        return

    for emp in employees:
        driver_id = emp['id']
        name = emp.get('name', 'Unknown')
        
        # 2. Sum WLP for this driver's orders (ALL non-cancelled)
        # We include Delivered orders because the Goal is the Total Day's Workload.
        res = supabase.table("orders").select("wlp_points")\
            .eq("driver_id", driver_id)\
            .neq("status", "Cancelled")\
            .execute()
            
        total_wlp = 0
        order_count = 0
        if res.data:
            order_count = len(res.data)
            for o in res.data:
                total_wlp += (o.get('wlp_points') or 0)
        
        # 3. Update this driver's goal
        supabase.table("app_employees").update({"daily_goal_points": total_wlp}).eq("id", driver_id).execute()
        print(f"Driver: {name} | Orders: {order_count} | New Goal: {total_wlp}")

if __name__ == "__main__":
    recalc_goals()
