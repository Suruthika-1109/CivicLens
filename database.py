
import sqlite3
import re
import pandas as pd

DB_NAME = "civiclens.db"


# Known area-name variations.
# Add more aliases here whenever needed.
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
    """Create a comparison key ignoring spaces and punctuation."""
    return re.sub(r"[^a-z0-9]", "", str(area).casefold())


def normalize_area(area):
    """
    Standardise area names:
    - Ignore uppercase and lowercase differences.
    - Remove unnecessary spaces.
    - Treat punctuation differences consistently.
    - Apply known area aliases.
    - Accept new, unknown area names.
    """

    if area is None:
        return ""

    cleaned = str(area).strip()

    # Replace punctuation with spaces.
    cleaned = re.sub(r"[^\w\s]", " ", cleaned)

    # Remove extra spaces.
    cleaned = " ".join(cleaned.split())

    if not cleaned:
        return ""

    key = area_key(cleaned)

    # Check known aliases.
    if key in AREA_ALIASES:
        return AREA_ALIASES[key]

    # Keep unknown area names instead of rejecting them.
    return cleaned.title()


def create_table():
    """Create the complaints table if it does not already exist."""

    conn = sqlite3.connect(DB_NAME)
    cursor = conn.cursor()

    cursor.execute("""
        CREATE TABLE IF NOT EXISTS complaints (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            category TEXT NOT NULL,
            area TEXT NOT NULL,
            description TEXT NOT NULL,
            date_reported TEXT NOT NULL,
            status TEXT DEFAULT 'Pending'
        )
    """)

    conn.commit()
    conn.close()


def add_complaint(category, area, description, date_reported):
    """Save a complaint with a standardised area name."""

    standard_area = normalize_area(area)

    conn = sqlite3.connect(DB_NAME)
    cursor = conn.cursor()

    cursor.execute("""
        INSERT INTO complaints
        (category, area, description, date_reported, status)
        VALUES (?, ?, ?, ?, ?)
    """, (
        category,
        standard_area,
        description,
        date_reported,
        "Pending"
    ))

    conn.commit()
    conn.close()


def get_complaints():
    """
    Retrieve complaints and standardise existing area names.
    Existing records are updated without deleting complaints.
    """

    conn = sqlite3.connect(DB_NAME)

    cursor = conn.cursor()
    cursor.execute("SELECT id, area FROM complaints")
    records = cursor.fetchall()

    for complaint_id, old_area in records:
        standard_area = normalize_area(old_area)

        if standard_area != old_area:
            cursor.execute(
                "UPDATE complaints SET area = ? WHERE id = ?",
                (standard_area, complaint_id)
            )

    conn.commit()

    df = pd.read_sql_query(
        "SELECT * FROM complaints ORDER BY id DESC",
        conn
    )

    conn.close()

    return df


def update_complaint_status(complaint_id, new_status):
    """Update the status of a complaint."""

    conn = sqlite3.connect(DB_NAME)
    cursor = conn.cursor()

    cursor.execute("""
        UPDATE complaints
        SET status = ?
        WHERE id = ?
    """, (new_status, complaint_id))

    conn.commit()
    conn.close()
