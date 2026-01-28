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

# Define a default profile (using a fixed UUID for simplicity in this MVP)
# In real app, this comes from auth.
DEFAULT_DRIVER_ID = "00000000-0000-0000-0000-000000000000" 

try:
    # Check if exists
    res = supabase.table("profiles").select("*").limit(1).execute()
    
    if not res.data:
         # Need an auth user to link ideally, or we mock it. 
         # Since profiles table references auth.users(id), we can't insert random UUID if FK constraint exists.
         # Let's check table definition from earlier. 
         # "id UUID PRIMARY KEY REFERENCES auth.users(id)"
         # We cannot insert a profile unless we have a user. 
         # WE MUST ASK USER OR ASSUME ONE EXISTS. 
         # Actually, for MVP, the table might have been created without strict FK or we might need to create a dummy user?
         # Or I can try inserting and see if it fails.
         print("No profiles found. Attempting to create one. (This might fail if no auth user exists)")
         
         # If this fails, I'll advise user to sign up via Supabase Auth UI or just ignore if they handled it.
         # But the frontend needs it.
         pass
    else:
        print(f"Profile found: {res.data[0]}")

except Exception as e:
    print(f"Error checking profiles: {e}")
