#!/usr/bin/env bash
# Counts rows in the orders table via psql inside the postgres container.
set -e

PGPASSWORD="app"

docker compose exec -T -e PGPASSWORD="$PGPASSWORD" postgres \
  psql -h localhost -U app -d app -c "SELECT count(*) FROM orders;"
