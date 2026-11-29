
from fastapi import APIRouter, HTTPException
from ..db import db
from ..schemas import LocationOut

router = APIRouter(prefix="/locations", tags=["Locations"])

@router.get("/", response_model=list[LocationOut])
def list_locations():
    with db() as conn:
        rows = conn.execute("SELECT * FROM location").fetchall()
        return [LocationOut(**dict(r)) for r in rows]


@router.get("/{loc_id}", response_model=LocationOut)
def get_location(loc_id: str):
    with db() as conn:
        row = conn.execute("SELECT * FROM location WHERE id = ?", (loc_id,)).fetchone()
        if not row:
            raise HTTPException(404, "Location not found")
        return LocationOut(**dict(row))


@router.get("/{loc_id}/lexemes")
def get_location_lexemes(loc_id: str):
    with db() as conn:
        rows = conn.execute(
            """
            SELECT l.id, l.lexeme, l.ipa, s.fa
            FROM lexeme l
            JOIN sense s ON s.lexeme_id = l.id
            JOIN lexeme_location ll ON ll.lexeme_id = l.id
            WHERE ll.location_id = ?
            """, (loc_id,)
        ).fetchall()
        return [{"id": r["id"], "lexeme": r["lexeme"], "ipa": r["ipa"], "gloss_fa": r["fa"]} for r in rows]
