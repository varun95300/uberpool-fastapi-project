from fastapi import FastAPI, Depends, HTTPException
from fastapi.middleware.cors import CORSMiddleware
from sqlalchemy.orm import Session
from typing import List

from . import crud, models, schemas
from .database import SessionLocal, engine # We no longer import Base here

# This line now uses the Base from the 'models' file to create the tables.
# This breaks the circular import.
models.Base.metadata.create_all(bind=engine)

# Initialize the FastAPI application
app = FastAPI(
    title="UberPool Ride Request API",
    description="An API to request and view shared rides.",
    version="1.0.0"
)

# --- CORS (Cross-Origin Resource Sharing) ---
# This middleware allows the frontend (running on a different domain/port)
# to communicate with this backend API.
app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],  # Allows all origins
    allow_credentials=True,
    allow_methods=["*"],  # Allows all methods (GET, POST, etc.)
    allow_headers=["*"],  # Allows all headers
)

# Dependency to get a database session for each request
def get_db():
    db = SessionLocal()
    try:
        yield db
    finally:
        db.close()


@app.get("/")
def read_root():
    return {"message": "Welcome to the UberPool Ride Request API"}

@app.post("/api/rides/request", response_model=schemas.Ride)
def create_ride(ride: schemas.RideCreate, db: Session = Depends(get_db)):
    """
    API Endpoint to create a new ride request.
    It takes the ride details, validates them using the RideCreate schema,
    and stores them in the database.
    """
    print(f"Received ride request: User '{ride.user_id}' from {ride.source_location_name} to {ride.destination_location_name}")
    # Here is where the data is passed to the CRUD function to store in Postgres
    print("We will store this data in Postgres now.")
    return crud.create_ride_request(db=db, ride=ride)


@app.get("/api/rides/{user_id}", response_model=List[schemas.Ride])
def read_user_rides(user_id: str, db: Session = Depends(get_db)):
    """
    API Endpoint to fetch all ride requests for a given user_id.
    """
    rides = crud.get_rides_by_user(db, user_id=user_id)
    if not rides:
        # You can decide to return an empty list or a 404
        # An empty list is often better for frontends.
        return []
    return rides

