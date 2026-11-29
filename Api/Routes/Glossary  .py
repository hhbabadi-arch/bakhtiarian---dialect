import json
from pathlib import Path
from fastapi import APIRouter, HTTPException

router = APIRouter(prefix="/glossary", tags=["Glossary"])
GLOSSARY_PATH = Path("data/glossary-quadrilingual.json")
GLOSSARY = json.loads(GLOSSARY_PATH.read_text(encoding="utf-8")) if GLOSSARY_PATH.exists() else {"categories": []}


@router.get("/")
def get_glossary():
    return GLOSSARY


@router.get("/categories")
def list_categories():
    return [
        {"id": c["id"], "names": c.get("name", {}), "count": len(c.get("terms", []))}
        for c in GLOSSARY.get("categories", [])
    ]


@router.get("/{category_id}")
def get_category(category_id: str):
    for c in GLOSSARY.get("categories", []):
        if c["id"] == category_id:
            return c
    raise HTTPException(404, "Category not found")


@router.get("/term/{term_id}")
def get_term(term_id: str):
    for c in GLOSSARY.get("categories", []):
        for t in c.get("terms", []):
            if t.get("id") == term_id:
                return {"category": c["id"], "term": t}
    raise HTTPException(404, "Term not found")
