from sqlalchemy.orm import Session
from sqlalchemy import create_engine
from app.models import User

e = create_engine("postgresql+psycopg2://postgres:postgres@localhost:5432/clericore", future=True)

with Session(e) as db:
    db.add(User(email="test@example.com"))
    db.commit()
    print([u.email for u in db.query(User).all()])