#!/usr/bin/env bash
# Hits the api in a loop so /metrics counters and api logs have data to look at.
while true; do
  curl -s http://localhost:8000/orders > /dev/null
  curl -s http://localhost:8000/users > /dev/null
  sleep 0.5
done
