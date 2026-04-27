#!/usr/bin/env bash
# Pulls the current request count per route from the api /metrics endpoint.
# Output: route counter pairs, one per line.
set -e

curl -s "http://localhost:8000/metrics" \
  | grep -E '^http_requests_total\{route=' \
  | sed -E 's/^http_requests_total\{route="([^"]+)"\} ([0-9.eE+-]+)$/\1\t\2/'
