-- Rename profiles to customers as requested
ALTER TABLE IF EXISTS profiles RENAME TO customers;

-- Add foreign key constraint to orders ensuring driver_id links to app_employees (if possible, or just logical)
-- We dropped the old constraint. Let's add the new one for correctness.
ALTER TABLE orders 
ADD CONSTRAINT orders_driver_id_fkey 
FOREIGN KEY (driver_id) 
REFERENCES app_employees(id);

-- Optional: ensure customers table works as expected or clean it up.
-- For now, renaming is enough to solve the "confusion".
