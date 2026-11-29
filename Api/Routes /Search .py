from fastapi import APIRouter, Query
from ..db import db
from ..schemas import SearchResult, SearchHit

router = APIRouter(prefix="/search", tags=["Search"])

@router.get("/", response_model=SearchResult)
def global_search(
    q: str = Query(..., min_length=2),
    lang: str = Query("fa", regex="^(fa|en|ar|fr|de)$"),
    limit: int = Query(20, ge=1, le=100),
):
    hits: list[SearchHit] = []

    with db() as conn:
        # ---------- مدخل‌ها ----------
        lex_sql = f"""
            SELECT DISTINCT l.id, l.lexeme, l.ipa, s.{lang} AS gloss
            FROM lexeme l
            LEFT JOIN sense s ON s.lexeme_id = l.id
            WHERE l.lexeme LIKE ? OR s.{lang} LIKE ?
            LIMIT ?
        """
        for r in conn.execute(lex_sql, (f"%{q}%", f"%{q}%", limit)).fetchall():
            hits.append(SearchHit(
                type="lexeme", id=r["id"], title=r["lexeme"],
                snippet=f"{r['ipa'] or ''} — {r['gloss'] or ''}".strip(" —"),
                lang=lang,
            ))

        # ---------- فولکلور ----------
        folk_sql = f"""
            SELECT id, title_fa, title_en, translation_{lang} AS tr
            FROM folklore
            WHERE title_fa LIKE ? OR title_en LIKE ? OR translation_{lang} LIKE ?
            LIMIT ?
        """
        for r in conn.execute(folk_sql, (f"%{q}%", f"%{q}%", f"%{q}%", limit)).fetchall():
            hits.append(SearchHit(
                type="folklore", id=r["id"],
                title=r["title_fa"] or r["title_en"],
                snippet=(r["tr"] or "")[:140], lang=lang,
            ))

        # ---------- مکان ----------
        loc_sql = """
            SELECT id, name_fa, name_en, description_fa
            FROM location
            WHERE name_fa LIKE ? OR name_en LIKE ? OR description_fa LIKE ?
            LIMIT ?
        """
        for r in conn.execute(loc_sql, (f"%{q}%", f"%{q}%", f"%{q}%", limit)).fetchall():
            hits.append(SearchHit(
                type="location", id=r["id"],
                title=r["name_fa"] or r["name_en"],
                snippet=(r["description_fa"] or "")[:140], lang=lang,
            ))

    return SearchResult(query=q, count=len(hits[:limit]), hits=hits[:limit])
