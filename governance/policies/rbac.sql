-- Roles
CREATE ROLE IF NOT EXISTS governance_admin NOINHERIT;
CREATE ROLE IF NOT EXISTS loader;
CREATE ROLE IF NOT EXISTS analytics_reader;
CREATE ROLE IF NOT EXISTS phi_reader; -- Restricted; only granted via approval

-- Users (examples, replace with real users)
-- CREATE USER app_loader WITH PASSWORD '***';
-- GRANT loader TO app_loader;

-- Schema privileges
GRANT USAGE ON SCHEMA staging, analytics, audit TO loader, analytics_reader, governance_admin;
GRANT SELECT, INSERT, UPDATE, DELETE ON ALL TABLES IN SCHEMA staging TO loader;
ALTER DEFAULT PRIVILEGES IN SCHEMA staging GRANT SELECT, INSERT, UPDATE, DELETE ON TABLES TO loader;

GRANT SELECT ON ALL TABLES IN SCHEMA analytics TO analytics_reader;
ALTER DEFAULT PRIVILEGES IN SCHEMA analytics GRANT SELECT ON TABLES TO analytics_reader;

-- PHI-like data is only available as masked in staging; raw PHI is never stored here.
-- If there were raw PHI tables, we'd restrict them to phi_reader only.

-- Example: Block access to internal IDs in staging for analytics readers
REVOKE SELECT ON ALL TABLES IN SCHEMA staging FROM analytics_reader;

-- Allow governance admin to read audit logs
GRANT SELECT ON ALL TABLES IN SCHEMA audit TO governance_admin;