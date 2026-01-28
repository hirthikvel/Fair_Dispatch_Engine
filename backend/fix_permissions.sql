-- Disable RLS on key tables to allow our custom 'app_employees' auth to work
-- without Supabase Auth policies blocking data access.

ALTER TABLE app_employees DISABLE ROW LEVEL SECURITY;
ALTER TABLE orders DISABLE ROW LEVEL SECURITY;

-- Just in case, grant access to anon/authenticated roles (standard Supabase roles)
GRANT ALL ON app_employees TO anon, authenticated, service_role;
GRANT ALL ON orders TO anon, authenticated, service_role;
