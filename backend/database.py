import os
from sqlalchemy import create_engine
from sqlalchemy.orm import sessionmaker

# --- Database Connection Setup ---
# This file is now ONLY responsible for setting up the connection engine
# and the session maker.

DATABASE_URL = os.getenv("DATABASE_URL", "postgresql://postgres:StratSG01!@localhost/ride_requests_db")

# The engine is the core interface to the database.
engine = create_engine(DATABASE_URL)

# SessionLocal is the factory that will create our database sessions (connections).
SessionLocal = sessionmaker(autocommit=False, autoflush=False, bind=engine)