from pydantic import BaseModel
from typing import Optional, List

class SenseOut(BaseModel):
    sense_id: int
    fa: Optional[str] = None
    en: Optional[str] = None
    ar: Optional[str] = None
    fr: Optional[str] = None
    de: Optional[str] = None
    example_bqi: Optional[str] = None
    example_fa: Optional[str] = None
    example_en: Optional[str] = None
    example_ar: Optional[str] = None
    example_fr: Optional[str] = None
    example_de: Optional[str] = None

class DerivedOut(BaseModel):
    form: str
    ipa: Optional[str] = None
    fa: Optional[str] = None
    en: Optional[str] = None
    ar: Optional[str] = None
    fr: Optional[str] = None
    de: Optional[str] = None

class LexemeOut(BaseModel):
    id: str
    lexeme: str
    ipa: Optional[str] = None
    transliteration: Optional[str] = None
    pos: Optional[str] = None
    region: Optional[str] = None
    status: Optional[str] = None
    ipa_status: Optional[str] = None
    false_friend: bool = False
    revision: Optional[str] = None
    folklore_ref: Optional[str] = None
    cultural_note_fa: Optional[str] = None
    cultural_note_en: Optional[str] = None
    cultural_note_ar: Optional[str] = None
    cultural_note_fr: Optional[str] = None
    cultural_note_de: Optional[str] = None
    senses: List[SenseOut] = []
    derived: List[DerivedOut] = []
    compounds: List[str] = []

class FolkloreOut(BaseModel):
    id: str
    type: Optional[str] = None
    genre: Optional[str] = None
    title_fa: Optional[str] = None
    title_en: Optional[str] = None
    title_ar: Optional[str] = None
    title_fr: Optional[str] = None
    title_de: Optional[str] = None
    text_bqi: Optional[list] = None
    ipa: Optional[list] = None
    translation_fa: Optional[str] = None
    translation_en: Optional[str] = None
    translation_ar: Optional[str] = None
    translation_fr: Optional[str] = None
    translation_de: Optional[str] = None
    region: Optional[str] = None
    status: Optional[str] = None

class LocationOut(BaseModel):
    id: str
    name_fa: str
    name_en: Optional[str] = None
    name_bqi: Optional[str] = None
    type: Optional[str] = None
    latitude: Optional[float] = None
    longitude: Optional[float] = None
    national_registry: Optional[str] = None
    period: Optional[str] = None
    region: Optional[str] = None
    description_fa: Optional[str] = None
    description_en: Optional[str] = None

class SearchHit(BaseModel):
    type: str          # lexeme | folklore | location | glossary
    id: str
    title: str
    snippet: Optional[str] = None
    lang: Optional[str] = None

class SearchResult(BaseModel):
    query: str
    count: int
    hits: List[SearchHit]
