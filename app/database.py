
# db_url = os.getenv("DATABASE_URL", "sqlite:///./products.db")
# engine = create_engine(db_url, connect_args={"check_same_thread": False} if "sqlite" in db_url else {})
# SessionLocal = sessionmaker(autocommit=False, autoflush=False, bind=engine)
# username = os.getenv("DB_USER")
# password = os.getenv("DB_PASSWORD")
# db_name = os.getenv("DB_NAME")

# db_url = f"postgresql://{username}:{password}@localhost:5432/{db_name}"

# print(f"Connecting to database at {db_url}")


from sqlalchemy import create_engine
from sqlalchemy.orm import sessionmaker
import os

db_url = "postgresql://postgres:123456@localhost:5432/postgres"
engine = create_engine(db_url)
SessionLocal = sessionmaker(autocommit=False, autoflush=False, bind=engine)