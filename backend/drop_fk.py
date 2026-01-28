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

# SQL to drop constraint.
# Since we don't have direct SQL execution capability via client easily without RPC,
# I will attempt to use a raw query if the library supports it (some versions do via rpc or just psql).
# Converting to a migration file is better, but I'll try to PRINT it for the user if I can't run it.
# Wait, I recall the user said "Done" earlier when I asked them to run SQL.
# I should probably ask them to run this too to be safe.
# BUT, I can try to hack it:
# If I use `postgres` library? No, I don't have the connection string with password usually, just URL/Key.
# So I will ask the User to running it.

print("Please run this SQL to allow assigning orders to the new Employee system:")
print("---------------------------------------------------")
print("ALTER TABLE orders DROP CONSTRAINT IF EXISTS orders_driver_id_fkey;")
print("---------------------------------------------------")
