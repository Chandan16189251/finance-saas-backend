#!/bin/sh

# entrypoint.sh

# Exit immediately if a command exits with a non-zero status
set -e

# Run migrations (if we had them set up fully with Alembic for prod)
# alembic upgrade head

# For now, we rely on the app starting up and creating tables
# or manual migration commands.

# Start the application
exec uvicorn app.main:app --host 0.0.0.0 --port 8000
