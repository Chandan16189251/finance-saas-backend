"""
Script to reset the database schema.
This drops the users table and recreates it with the new schema.

WARNING: This will delete all existing users!
In production, we would use Alembic migrations (Phase 4).
"""
from app.db.session import engine
from app.db.base import Base
from app.users.models import User

print("⚠️  WARNING: This will drop the 'users' table and all data!")
print("Dropping users table...")

# Drop the users table
Base.metadata.drop_all(bind=engine, tables=[User.__table__])
print("✅ Users table dropped")

# Recreate with new schema
print("Creating users table with new schema (role, is_active columns)...")
Base.metadata.create_all(bind=engine)
print("✅ Users table created with new schema")

print("\n🎉 Database schema updated successfully!")
print("You can now register users with roles: 'user', 'admin', or 'auditor'")
