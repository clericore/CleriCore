import configparser, pathlib
from sqlalchemy import create_engine, text

# read the SAME URL Alembic uses
ini = pathlib.Path("alembic.ini")
cfg = configparser.ConfigParser()
cfg.read(ini)
url = cfg["alembic"]["sqlalchemy.url"]

engine = create_engine(url, future=True)
with engine.begin() as conn:
    cur = conn.execute(text("select version_num from alembic_version")).scalar()
    if cur is None:
        conn.execute(text("insert into alembic_version (version_num) values (:v)"),
                     {"v": "21e532ea516a"})
    else:
        conn.execute(text("update alembic_version set version_num=:v"),
                     {"v": "21e532ea516a"})
print("Stamped to 21e532ea516a")