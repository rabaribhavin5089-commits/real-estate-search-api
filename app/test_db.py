
from sqlalchemy import text
from app.database import engine

try:
    with engine.connect() as connection:
        result = connection.execute(text("SELECT DATABASE()"))
        print("Database Connected:", result.scalar())

except Exception as e:
    print("Database Connection Failed:", e)
