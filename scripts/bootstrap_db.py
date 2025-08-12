from sqlalchemy import create_engine
from app.models import Base

engine = create_engine("postgresql+psycopg2://postgres:postgres@localhost:5432/clericore", future=True)
Base.metadata.create_all(engine)
print("Tables created.")