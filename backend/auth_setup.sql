-- Create a custom table for employees to handle "Employee ID" login
-- bypassing strict Supabase Auth for this MVP to allow easy seeding.

CREATE TABLE IF NOT EXISTS app_employees (
  id UUID PRIMARY KEY DEFAULT gen_random_uuid(),
  employee_id TEXT UNIQUE NOT NULL,
  password TEXT NOT NULL, -- Storing plain text for Hackathon MVP as requested (simple credential)
  name TEXT,
  daily_goal_points INT DEFAULT 0,
  monthly_goal_points INT DEFAULT 0,
  points_achieved_today INT DEFAULT 0,
  points_achieved_month INT DEFAULT 0
);

-- Update orders to link to this new table logically (no strict FK needed for flexibility, or we can add it)
-- We will just use the same 'driver_id' column in orders.
