from sqlalchemy import create_engine
from sqlalchemy.orm import sessionmaker
from config import settings

sync_engine = create_engine(
    url=settings.DATABASE_URL_psycopg,
    pool_pre_ping=True,
)
SyncSession = sessionmaker(bind=sync_engine, expire_on_commit=False)
