from dotenv import load_dotenv
import os
from sqlalchemy import create_engine, inspect, text

load_dotenv()
url = os.getenv("DATABASE_URL") or "postgresql+psycopg2://postgres:postgres@localhost:5432/clericore"
e = create_engine(url, future=True)
insp = inspect(e)
cols = [c['name'] for c in insp.get_columns('users')]
with e.connect() as c:
    ver = c.execute(text('select version_num from alembic_version')).scalar()
print('URL:', url)
print('Columns:', cols)
print('Alembic version:', ver)