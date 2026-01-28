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

# SQL to create table
query = """
CREATE TABLE IF NOT EXISTS app_employees (
  id UUID PRIMARY KEY DEFAULT gen_random_uuid(),
  employee_id TEXT UNIQUE NOT NULL,
  password TEXT NOT NULL,
  name TEXT,
  daily_goal_points INT DEFAULT 0,
  monthly_goal_points INT DEFAULT 0,
  points_achieved_today INT DEFAULT 0,
  points_achieved_month INT DEFAULT 0
);
"""

try:
    # Supabase-py doesn't have direct 'query' for DDL easily exposed in all versions 
    # unless using rpc or if enabled. 
    # BUT we can just use the table access to check or try a dummy insert to trigger error? 
    # No, we need DDL. Use the SQL editor? 
    # Wait, the previous seed script failed largely due to logic.
    # I'll rely on the user running the SQL OR Try to use a stored procedure if available.
    # Actually, for MVP, I can use the PostgREST API to simple inserts, but creating table requires SQL.
    # I WILL PRINT THE SQL AND ASK USER TO RUN IT IF I CAN'T.
    # But wait, looking at `database_setup.sql`, the user *ran* it before? 
    # The user prompted "Lets create profiles in the backend". 
    # I'll Assume the user has SQL editor access.
    # BUT I can try to use a little trick: The MCP server failed but maybe my python script works?
    # No, python client is strictly PostgREST.
    
    # RE-EVALUATION:
    # I cannot create tables via standard Supabase Python Client (PostgREST) unless I call a predefined RPC function that executes logic.
    # I will output the SQL instruction for the user clearly.
    # AND I will proceed assuming the table exists (optimistic). 
    # Actually, if I can't create the table, I can't login.
    
    # Alternative:
    # Use the existing `profiles` table but just IGNORE the FK constraint for now?
    # No, Insert fails.
    
    print("Please run the SQL in 'backend/auth_setup.sql' in your Supabase SQL Editor.")
    
except Exception as e:
    print(e)
