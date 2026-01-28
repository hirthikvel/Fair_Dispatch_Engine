-- Drop the old profiles table (renamed to customers if you ran the previous SQL, or just profiles)
-- This confirms we are strictly using 'app_employees' for driver data.

DROP TABLE IF EXISTS customers CASCADE;
DROP TABLE IF EXISTS profiles CASCADE;

-- If you really want to link auth.users to app_employees in the future,
-- you would add a column: ALTER TABLE app_employees ADD COLUMN auth_user_id UUID REFERENCES auth.users(id);
-- For now, the system works independently which matches the MVP need.
