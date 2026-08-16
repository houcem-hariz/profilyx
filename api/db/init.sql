CREATE EXTENSION IF NOT EXISTS vector;
CREATE EXTENSION IF NOT EXISTS "pgcrypto";

-- Application tables are also created by SQLAlchemy on API startup (create_all).
-- This SQL remains the place for Postgres extensions.
