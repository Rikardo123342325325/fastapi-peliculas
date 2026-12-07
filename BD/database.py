import os
from sqlalchemy import create_engine
from sqlalchemy.orm.session import sessionmaker
from sqlalchemy.ext.declarative import declarative_base

sqliteName = 'movies.sqlite'
base_dir = os.path.dirname(os.path.realpath(__file__))
sqlite_url = f"sqlite:///{os.path.join(base_dir, sqliteName)}"

# Toma DATABASE_URL en Render; si no existe, usa SQLite local
databaseUrl = os.getenv("DATABASE_URL", sqlite_url)

# Render entrega 'postgres://', SQLAlchemy exige 'postgresql://'
if databaseUrl.startswith("postgres://"):
    databaseUrl = databaseUrl.replace("postgres://", "postgresql://", 1)

engine = create_engine(databaseUrl, echo=True)

Session = sessionmaker(bind=engine)

Base = declarative_base()

