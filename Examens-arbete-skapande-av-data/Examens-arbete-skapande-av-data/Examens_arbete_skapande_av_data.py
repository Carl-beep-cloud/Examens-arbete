print("hello")
import json
import csv
import os
import random
from datetime import datetime

# BASE_DIR = "generated_data"

BASE_DIR = os.path.join(os.path.dirname(__file__), "generated_data")


DATABASES = ["sql", "mongodb", "redis", "cassandra", "neo4j"]
TESTS = ["insert", "read_single", "read_bulk"]
SIZES = [1000, 5000, 10000, 50000]


def ensure_dirs():
    for db in DATABASES:
        for test in TESTS:
            path = os.path.join(BASE_DIR, db, test)
            os.makedirs(path, exist_ok=True)


def generate_record(record_id):
    return {
        "id": record_id,
        "name": f"User_{record_id}",
        "email": f"user{record_id}@example.com",
        "age": random.randint(18, 80),
        "created_at": datetime.utcnow().isoformat()
    }


# ---------- SQL ----------
def generate_sql_data(size):
    records = [generate_record(i) for i in range(1, size + 1)]

    file_path = f"{BASE_DIR}/sql/insert/sql_insert_{size}.csv"
    with open(file_path, "w", newline="") as f:
        writer = csv.DictWriter(f, fieldnames=records[0].keys())
        writer.writeheader()
        writer.writerows(records)

    # Single read
    with open(f"{BASE_DIR}/sql/read_single/sql_read_single_{size}.txt", "w") as f:
        f.write(str(random.randint(1, size)))

    # Bulk read
    bulk_ids = list(range(1, size + 1))
    with open(f"{BASE_DIR}/sql/read_bulk/sql_read_bulk_{size}.json", "w") as f:
        json.dump(bulk_ids, f)


# ---------- MongoDB ----------
def generate_mongodb_data(size):
    records = []
    for i in range(1, size + 1):
        r = generate_record(i)
        r["_id"] = r.pop("id")
        records.append(r)

    with open(f"{BASE_DIR}/mongodb/insert/mongo_insert_{size}.json", "w") as f:
        json.dump(records, f, indent=2)

    with open(f"{BASE_DIR}/mongodb/read_single/mongo_read_single_{size}.txt", "w") as f:
        f.write(str(random.randint(1, size)))

    with open(f"{BASE_DIR}/mongodb/read_bulk/mongo_read_bulk_{size}.json", "w") as f:
        json.dump([r["_id"] for r in records], f)


# ---------- Redis ----------
def generate_redis_data(size):
    records = {}
    for i in range(1, size + 1):
        records[str(i)] = generate_record(i)

    with open(f"{BASE_DIR}/redis/insert/redis_insert_{size}.json", "w") as f:
        json.dump(records, f, indent=2)

    with open(f"{BASE_DIR}/redis/read_single/redis_read_single_{size}.txt", "w") as f:
        f.write(str(random.randint(1, size)))

    with open(f"{BASE_DIR}/redis/read_bulk/redis_read_bulk_{size}.json", "w") as f:
        json.dump(list(records.keys()), f)


# ---------- Cassandra ----------
def generate_cassandra_data(size):
    records = [generate_record(i) for i in range(1, size + 1)]

    with open(f"{BASE_DIR}/cassandra/insert/cassandra_insert_{size}.json", "w") as f:
        json.dump(records, f, indent=2)

    with open(f"{BASE_DIR}/cassandra/read_single/cassandra_read_single_{size}.txt", "w") as f:
        f.write(str(random.randint(1, size)))

    with open(f"{BASE_DIR}/cassandra/read_bulk/cassandra_read_bulk_{size}.json", "w") as f:
        json.dump([r["id"] for r in records], f)


# ---------- Neo4j ----------
def generate_neo4j_data(size):
    nodes = []
    for i in range(1, size + 1):
        node = generate_record(i)
        nodes.append(node)

    with open(f"{BASE_DIR}/neo4j/insert/neo4j_nodes_{size}.json", "w") as f:
        json.dump(nodes, f, indent=2)

    with open(f"{BASE_DIR}/neo4j/read_single/neo4j_read_single_{size}.txt", "w") as f:
        f.write(str(random.randint(1, size)))

    with open(f"{BASE_DIR}/neo4j/read_bulk/neo4j_read_bulk_{size}.json", "w") as f:
        json.dump([n["id"] for n in nodes], f)


def main():
    ensure_dirs()

    for size in SIZES:
        generate_sql_data(size)
        generate_mongodb_data(size)
        generate_redis_data(size)
        generate_cassandra_data(size)
        generate_neo4j_data(size)

    print("All test data generated successfully!")


if __name__ == "__main__":
    main()
    