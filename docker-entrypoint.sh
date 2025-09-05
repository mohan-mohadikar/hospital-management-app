#!/usr/bin/env bash
set -e

# wait-for-postgres function (simple)
hostport=$(python - <<'PY'
import os, sys
u = os.environ.get("DATABASE_URL")
# expects form: postgresql://user:pass@host:port/db
print(u if u else "")
PY
)

# simple wait using psql if available; fallback sleep
# We'll try to run migrations then start the server

echo "Running DB migrations..."
poetry run flask db upgrade

echo "Starting server..."
exec "$@"