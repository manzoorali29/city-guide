# app/schemas.py
from pydantic import BaseModel

class Place(BaseModel):
    id: str
    name: str
    type: str
    latitude: float
    longitude: float
    short_description: str | None = None
    long_description: str | None = None