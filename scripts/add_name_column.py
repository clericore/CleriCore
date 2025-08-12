from dotenv import load_dotenv
import os
from sqlalchemy import create_engine, text

load_dotenv()
url = os.getenv("DATABASE_URL") or "postgresql+psycopg2://postgres:postgres@localhost:5432/clericore"
e = create_engine(url, future=True)
with e.begin() as conn:
    conn.execute(text("alter table if exists users add column if not exists name varchar(255)"))
print("OK: users.name added (or already present) on", url)