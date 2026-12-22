
import re
import pandas as pd
import streamlit as st
from supabase import create_client

# Supabase connection
@st.cache_resource
def get_supabase():
    url = st.secrets["SUPABASE_URL"]
    key = st.secrets["SUPABASE_SECRET_KEY"]
    return create_client(url, key)


# Known area-name variations
AREA_ALIASES = {
    "annanagar": "Anna Nagar",
    "tnagar": "T Nagar",
    "t nagar": "T Nagar",
    "besantnagar": "Besant Nagar",
    "velachery": "Velachery",
    "adyar": "Adyar",
    "mylapore": "Mylapore",
    "tambaram": "Tambaram",
    "chromepet": "Chromepet",
    "porur": "Porur",
    "guindy": "Guindy",
    "egmore": "Egmore",
    "nungambakkam": "Nungambakkam",
    "kodambakkam": "Kodambakkam",
    "triplicane": "Triplicane",
    "royapettah": "Royapettah",
    "thiruvanmiyur": "Thiruvanmiyur",
    "madipakkam": "Madipakkam",
    "perungudi": "Perungudi",
    "sholinganallur": "Sholinganallur",
}


def area_key(area):
    return re.sub(r"[^a-z0-9]", "", str(area).casefold())


def normalize_area(area):
    if area is None:
        return ""

    cleaned = str(area).strip()
    cleaned = re.sub(r"[^\w\s]", " ", cleaned)
    cleaned = " ".join(cleaned.split())

    if not cleaned:
        return ""

    key = area_key(cleaned)

    if key in AREA_ALIASES:
        return AREA_ALIASES[key]

    return cleaned.title()


def create_table():
    """Check the existing Supabase complaints table."""
    supabase = get_supabase()
    supabase.table("complaints").select("id").limit(1).execute()


def add_complaint(category, area, description, date_reported):
    """Save a new complaint in Supabase."""

    standard_area = normalize_area(area)

    supabase = get_supabase()

    supabase.table("complaints").insert({
        "category": category,
        "area": standard_area,
        "description": description,
        "date_reported": str(date_reported),
        "status": "Pending"
    }).execute()


def get_complaints():
    """Retrieve complaints from Supabase."""

    supabase = get_supabase()

    response = (
        supabase.table("complaints")
        .select("*")
        .order("id", desc=True)
        .execute()
    )

    columns = [
        "id",
        "category",
        "area",
        "description",
        "date_reported",
        "status"
    ]

    df = pd.DataFrame(response.data or [], columns=columns)

    if not df.empty:
        df["area"] = df["area"].apply(normalize_area)

    return df


def update_complaint_status(complaint_id, new_status):
    """Update complaint status in Supabase."""

    supabase = get_supabase()

    supabase.table("complaints").update({
        "status": new_status
    }).eq("id", complaint_id).execute()
