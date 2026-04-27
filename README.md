# lab-a2-faults

Starter repo for Module 3, Lab 02. A small `api` + `postgres` stack with a `./break` script that toggles four pre-built faults on and off.

## Layout

```text
lab-a2-faults/
├── docker-compose.yml
├── .env
├── Makefile
├── break              fault toggle script
├── load.sh            background traffic generator
├── app/               FastAPI service
│   ├── Dockerfile
│   ├── requirements.txt
│   └── main.py
├── db/
│   └── seed.sql
├── queries/
│   └── request_rate.sh
└── scripts/
    └── check_orders.sh
```

## Quick start

```bash
make up
curl http://localhost:8000/health
```

Postgres seeds itself the first time it boots (10k users, 10k orders).

## Fault toggle

```bash
./break bad-env       # api container will not start, missing DATABASE_URL
./break promql-typo   # queries/request_rate.sh returns empty results
./break psql-creds    # scripts/check_orders.sh fails with auth error
./break empty-logs    # docker compose logs api returns nothing (silent wrong result)
./break reset         # revert all four faults
```

Always run `./break reset` between scenarios.

## Tear down

```bash
make down
```
