import json
from fastapi import APIRouter, HTTPException, Query
from ..db import db
from ..schemas import FolkloreOut

router = APIRouter(prefix="/folklore", tags=["Folklore"])

@router.get("/", response_model=list[FolkloreOut])
def list_folklore(
    region: str | None = None,
    type: str | None = None,
    limit: int = Query(50, ge=1, le=200),
    offset: int = Query(0, ge=0),
):
    with db() as conn:
        where, params = [], []
        if region:
            where.append("region = ?"); params.append(region)
        if type:
            where.append("type = ?"); params.append(type)
        sql = "SELECT * FROM folklore"
        if where:
            sql += " WHERE " + " AND ".join(where)
        sql += " LIMIT ? OFFSET ?"
        params += [limit, offset]
        rows = conn.execute(sql, params).fetchall()
        return [_row_to_folklore(r) for r in rows]


@router.get("/{folk_id}", response_model=FolkloreOut)
def get_folklore(folk_id: str):
    with db() as conn:
        row = conn.execute("SELECT * FROM folklore WHERE id = ?", (folk_id,)).fetchone()
        if not row:
            raise HTTPException(404, "Folklore item not found")
        return _row_to_folklore(row)


def _row_to_folklore(row):
    return FolkloreOut(
        id=row["id"],
        type=row["type"],
        genre=row["genre"],
        title_fa=row["title_fa"],
        title_en=row["title_en"],
        title_ar=row["title_ar"] if "title_ar" in row.keys() else None,
        title_fr=row["title_fr"] if "title_fr" in row.keys() else None,
        title_de=row["title_de"] if "title_de" in row.keys() else None,
        text_bqi=json.loads(row["text_bqi"]) if row["text_bqi"] else None,
        ipa=json.loads(row["ipa"]) if row["ipa"] else None,
        translation_fa=row["translation_fa"],
        translation_en=row["translation_en"],
        translation_ar=row["translation_ar"] if "translation_ar" in row.keys() else None,
        translation_fr=row["translation_fr"] if "translation_fr" in row.keys() else None,
        translation_de=row["translation_de"] if "translation_de" in row.keys() else None,
        region=row["region"],
        status=row["status"],
    )
