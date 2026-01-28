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

def reset_system():
    print("Resetting Hirthik (2323) and Ashwin...")

    try:
        # 1. Delete Orders for Hirthik (2323) and Ashwin
        # First get their IDs
        emps = supabase.table("app_employees").select("*").in_("employee_id", ["2323", "ashwin"]).execute().data
        
        if not emps:
            print("Employees not found.")
            return

        ids = [e['id'] for e in emps]
        
        # Delete orders
        supabase.table("orders").delete().in_("driver_id", ids).execute()
        print(f"Deleted orders for {len(ids)} employees.")

        # 2. Reset Employee Stats
        supabase.table("app_employees").update({
            "points_achieved_today": 0,
            "daily_goal_points": 0,
            "points_achieved_month": 0,
            "monthly_goal_points": 300000 
        }).in_("id", ids).execute()
        
        print("Reset stats to 0.")
        print("System Clean.")

    except Exception as e:
        print(f"Error resetting: {e}")

if __name__ == "__main__":
    reset_system()
