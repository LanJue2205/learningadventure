from sqlalchemy import inspect
from db.database import engine

inspector = inspect(engine)

for table in ("users", "user_sessions"):
    if table not in inspector.get_table_names():
        print(f"{table}: not created")
        continue

    print(f"\n{table}:")
    for column in inspector.get_columns(table):
        if column["name"] in ("username", "id"):
            print(column["name"], column["type"], "nullable:", column["nullable"])

    print("indexes:", inspector.get_indexes(table))