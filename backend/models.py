from sqlalchemy import Column, Integer, String, Float, DateTime
from sqlalchemy.sql import func
from sqlalchemy.ext.declarative import declarative_base

# The Declarative Base is now defined HERE, in the models file.
# All of our table models will inherit from this Base.
Base = declarative_base()

class Ride(Base):
    """
    SQLAlchemy model for the 'rides' table.
    This defines the schema of our database table.
    """
    __tablename__ = "rides"

    id = Column(Integer, primary_key=True, index=True)
    user_id = Column(String, index=True, nullable=False)
    source_location_name = Column(String, nullable=False)
    source_latitude = Column(Float, nullable=False)
    source_longitude = Column(Float, nullable=False)
    destination_location_name = Column(String, nullable=False)
    destination_latitude = Column(Float, nullable=False)
    destination_longitude = Column(Float, nullable=False)
    created_at = Column(DateTime(timezone=True), server_default=func.now())

