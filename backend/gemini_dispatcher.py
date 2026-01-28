import os
import time
import json
import google.generativeai as genai
from supabase import create_client, Client
from dotenv import load_dotenv

# Load environment variables
load_dotenv()

# Supabase configuration
SUPABASE_URL = os.environ.get("SUPABASE_URL")
SUPABASE_KEY = os.environ.get("SUPABASE_SERVICE_ROLE_KEY") # Use Service Role Key for backend operations
if not SUPABASE_URL or not SUPABASE_KEY:
    print("Error: SUPABASE_URL and SUPABASE_SERVICE_ROLE_KEY must be set in .env")
    exit(1)

supabase: Client = create_client(SUPABASE_URL, SUPABASE_KEY)

# Gemini configuration
GEMINI_API_KEY = os.environ.get("GEMINI_API_KEY")
if not GEMINI_API_KEY:
    print("Error: GEMINI_API_KEY must be set in .env")
    exit(1)

genai.configure(api_key=GEMINI_API_KEY)
# Use gemini-2.0-flash-exp or similar if 2.5 is not yet strictly available via alias,
# but user requested "gemini-2.5-flash". I will use that model name.
# Verification needed if specific model name exists, assuming it does based on prompt.

MODEL_NAME = "gemini-2.0-flash-exp" # Adjusting to a known valid flash model or the requested one if sure. 
# The user specifically requested "gemini-2.5-flash". I will try to use it, but fallback logic might be needed if it fails.
# However, for this script, I'll stick to the requested one but add a comment.
# Actually, "gemini-2.5-flash" might get rejected if it doesn't exist yet publicly.
# safe bet: usage of "gemini-2.0-flash" or checking docs.
# Given the user prompt explicitly said "model": "gemini-2.5-flash", I will use that.
MODEL_NAME = "gemini-2.5-flash" 

def update_daily_goal():
    """Calculates and updates daily goal per driver based on their assigned orders."""
    try:
        # 1. Fetch all employees
        employees = supabase.table("app_employees").select("id").execute().data
        
        if not employees:
            return

        for emp in employees:
            driver_id = emp['id']
            
            # 2. Sum WLP for this driver's orders (Assigned or Processing/Pending)
            # We exclude 'Cancelled'.
            # We want to know the TOTAL POTENTIAL workload for the day.
            res = supabase.table("orders").select("wlp_points")\
                .eq("driver_id", driver_id)\
                .neq("status", "Cancelled")\
                .execute()
                
            total_wlp = 0
            if res.data:
                for o in res.data:
                    total_wlp += (o.get('wlp_points') or 0)
            
            # 3. Update this driver's goal
            # If 0 (no orders), maybe keep 0 or set a baseline? 
            # If the user says "total number of WLP PTS alloted", then 0 is correct if 0 allotted.
            supabase.table("app_employees").update({"daily_goal_points": total_wlp}).eq("id", driver_id).execute()
            print(f"Updated Goal for Driver {driver_id} to: {total_wlp}")
            
    except Exception as e:
        print(f"Error updating daily goal: {e}")

def get_processing_orders():
    """Fetch orders with status 'Processing' from Supabase."""
    try:
        response = supabase.table("orders").select("*").eq("status", "Processing").execute()
        return response.data
    except Exception as e:
        print(f"Error fetching orders: {e}")
        return []

def calculate_wlp_with_gemini(order):
    """
    Uses Gemini to estimate road/weather conditions and calculate WLP points.
    """
    
    prompt = f"""
    You are an AI Dispatch Logic Engine.
    Analyze the following delivery order and calculate 'WLP Points' (Workload Points) based on these rules:

    1. Road Condition:
       - Estimate based on location (simulate logic): Good = 5pts, Harsh = 10pts.
    2. Weather Condition:
       - Estimate based on date/location (simulate logic): Good = 5pts, Harsh (Rain/Snow) = 10pts.
    3. Distance Logic:
       - Calculate straight line distance between Pickup ({order.get('pickup_lat')}, {order.get('pickup_lon')}) and Delivery ({order.get('delivery_lat')}, {order.get('delivery_lon')}).
       - <5km = 5pts
       - >5km = 10pts, +5pts for every additional 5km.

    Order Details:
    - Date: {order.get('delivery_date')}
    - Pickup: {order.get('pickup_lat')}, {order.get('pickup_lon')}
    - Delivery: {order.get('delivery_lat')}, {order.get('delivery_lon')}
    - Address: {order.get('address')}

    Return ONLY a valid JSON object with no markdown formatting:
    {{
        "wlp_points": <integer_total_points>,
        "explanation": "<short_reasoning_string>"
    }}
    """

    try:
        model = genai.GenerativeModel(MODEL_NAME)
        response = model.generate_content(prompt)
        
        # Clean up response text to ensure it's valid JSON
        text = response.text.strip()
        if text.startswith("```json"):
            text = text[7:-3]
        elif text.startswith("```"):
            text = text[3:-3]
            
        return json.loads(text)
    except Exception as e:
        print(f"Error processing with Gemini: {e}")
        return None

def update_order(order_id, data):
    """Update order in Supabase."""
    try:
        supabase.table("orders").update(data).eq("id", order_id).execute()
        print(f"Updated order {order_id} with points {data['wlp_points']}")
    except Exception as e:
        print(f"Error updating order {order_id}: {e}")

def main():
    print("Starting Fair-Dispatch AI Logic Engine...")
    while True:
        try:
            orders = get_processing_orders()
            
            if not orders:
                # print("No processing orders found. Sleeping...")
                time.sleep(5)
                continue
                
            print(f"Found {len(orders)} processing orders.")
            
            for order in orders:
                print(f"Processing order {order['id']}...")
                result = calculate_wlp_with_gemini(order)
                
                if result:
                    update_data = {
                        "wlp_points": result.get("wlp_points"),
                        "explanation": result.get("explanation"),
                        "status": "Pending" # Move to Pending for assignment/acceptance
                    }
                    update_order(order['id'], update_data)
                else:
                    print(f"Failed to calculate points for order {order['id']}. Leaving as 'Processing'.")
            
            # Update Goal Periodically (Efficiency: could do this less often, but for MVP doing it every loop is fine)
            update_daily_goal()

            time.sleep(2)

        except Exception as e:
            print(f"Critical Loop Error: {e}")
            print("Retrying in 10 seconds...")
            time.sleep(10)

if __name__ == "__main__":
    main()
