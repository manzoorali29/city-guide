# app/main.py

from fastapi import FastAPI
from app.database import supabase

app = FastAPI(title="City Guide API")

# -------------------------
# HEALTH CHECK
# -------------------------
@app.get("/health")
def health():
    return {"status": "ok"}

# -------------------------
# GET ALL PLACES
# -------------------------
@app.get("/places")
def get_places():
    response = supabase.table("places").select("*").execute()
    return response.data

# -------------------------
# GET SINGLE PLACE
# -------------------------
@app.get("/places/{place_id}")
def get_place(place_id: str):
    response = (
        supabase.table("places")
        .select("*")
        .eq("id", place_id)
        .single()
        .execute()
    )
    return response.data

# -------------------------
# GET RELATIONS
# -------------------------
@app.get("/relations")
def get_relations():
    response = supabase.table("relations").select("*").execute()
    return response.data