from sqlalchemy import text
from db.database import engine  # change to your actual module path

with engine.connect() as connection:
    result = connection.execute(text("SELECT 1"))
    print(result.scalar())