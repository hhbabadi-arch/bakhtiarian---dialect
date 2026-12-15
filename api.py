
from fastapi import FastAPI, HTTPException, Query
from fastapi.middleware.cors import CORSMiddleware
from typing import Optional, List
import json

app = FastAPI(
    title="Bakhtiari Dictionary API",
    description="API for accessing the Bakhtiari language corpus, speakers, vocabulary, and cultural heritage.",
    version="2.0.0",
    contact={
        "name": "Hamidreza Habibi Babadi",
        "url": "https://hhbabadi-arch.github.io/bakhtiarian---dialect/",
    },
    license_info={
        "name": "CC-BY-4.0",
        "url": "https://creativecommons.org/licenses/by/4.0/",
    },
)

# Allow cross-origin requests
app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

# --- Root Endpoint ---
@app.get("/")
def read_root():
    return {
        "message": "Welcome to the Bakhtiari Dictionary API",
        "version": "2.0.0",
        "documentation": "/docs",
        "project": "Comprehensive Dictionary of the Bakhtiari Dialect",
        "license": "CC-BY-4.0",
        "glottolog": "bakh1245",
        "iso_639_3": "bqi",
        "endpoints": [
            "/speakers/",
            "/vocabulary/",
            "/vocabulary/search/",
            "/proverbs/",
            "/plant-vocabulary/",
            "/clothing/",
            "/ceremonies/",
            "/statistics/",
        ],
    }

# --- Speakers Endpoints ---
@app.get("/speakers/")
def get_speakers():
    """Returns the list of 23 documented speakers."""
    speakers = [
        {"id": "SPK-01", "name": "فرهاد امانی بابادی", "region": "کوهرنگ", "branch": "هفت‌لنگ", "gender": "M", "proficiency": "متوسط"},
        {"id": "SPK-02", "name": "سجاد رئیسی", "region": "کوهرنگ", "branch": "هفت‌لنگ", "gender": "M", "proficiency": "عالی"},
        {"id": "SPK-03", "name": "صغری میراحمدی", "region": "کوهرنگ", "branch": "هفت‌لنگ", "gender": "F", "proficiency": "عالی"},
        {"id": "SPK-04", "name": "ساناز بهرامی", "region": "کوهرنگ", "branch": "هفت‌لنگ", "gender": "F", "proficiency": "عالی"},
        {"id": "SPK-05", "name": "مهدی حسین‌پور", "region": "کوهرنگ", "branch": "هفت‌لنگ", "gender": "M", "proficiency": "عالی"},
        {"id": "SPK-06", "name": "گویشور ناشناس", "region": "ایذه", "branch": "چهارلنگ", "gender": "M", "proficiency": "خوب"},
        {"id": "SPK-07", "name": "عباس سلحشور", "region": "لنجان", "branch": "هفت‌لنگ", "gender": "M", "proficiency": "عالی"},
        {"id": "SPK-08", "name": "لقمان سلطانی", "region": "اردل", "branch": "هفت‌لنگ", "gender": "M", "proficiency": "عالی"},
        {"id": "SPK-09", "name": "حاجتمراد خلفیان", "region": "بروجن", "branch": "هفت‌لنگ", "gender": "M", "proficiency": "عالی"},
        {"id": "SPK-10", "name": "بهمن هزاریان", "region": "لالی", "branch": "هفت‌لنگ", "gender": "M", "proficiency": "عالی"},
        {"id": "SPK-11", "name": "فریبرز حاتم‌زاده", "region": "اردل", "branch": "هفت‌لنگ", "gender": "M", "proficiency": "عالی"},
        {"id": "SPK-12", "name": "داریوش قاسمی", "region": "کوهرنگ", "branch": "هفت‌لنگ", "gender": "M", "proficiency": "عالی"},
        {"id": "SPK-13", "name": "منوچهر حبیبی بابادی", "region": "کوهرنگ", "branch": "هفت‌لنگ", "gender": "M", "proficiency": "خوب"},
        {"id": "SPK-14", "name": "محسن حسین‌زاده", "region": "کیار", "branch": "هفت‌لنگ", "gender": "M", "proficiency": "عالی"},
        {"id": "SPK-15", "name": "جمشید اسکندری", "region": "خدرآباد", "branch": "هفت‌لنگ", "gender": "M", "proficiency": "عالی"},
        {"id": "SPK-16", "name": "منیژه اسکندری", "region": "بروجن", "branch": "هفت‌لنگ", "gender": "F", "proficiency": "عالی"},
        {"id": "SPK-17", "name": "رامین اسکندری", "region": "مسجدسلیمان", "branch": "هفت‌لنگ", "gender": "M", "proficiency": "عالی"},
        {"id": "SPK-18", "name": "ایرج علی‌خانپور", "region": "کوهرنگ", "branch": "هفت‌لنگ", "gender": "M", "proficiency": "خوب"},
        {"id": "SPK-19", "name": "قربانعلی اتابکی", "region": "بهبهان", "branch": "هفت‌لنگ", "gender": "M", "proficiency": "عالی"},
        {"id": "SPK-20", "name": "قاسم کیانی", "region": "آبادان", "branch": "چهارلنگ", "gender": "M", "proficiency": "متوسط"},
        {"id": "SPK-21", "name": "نادر میر بختیار", "region": "کیار", "branch": "هفت‌لنگ", "gender": "M", "proficiency": "عالی"},
        {"id": "SPK-22", "name": "گویشور ناشناس", "region": "نامشخص", "branch": "نامشخص", "gender": "نامشخص", "proficiency": "عالی"},
        {"id": "SPK-24", "name": "مهناز طاهری", "region": "اندیکا/لالی", "branch": "هفت‌لنگ", "gender": "F", "proficiency": "عالی"},
    ]
    return {"status": "success", "count": len(speakers), "data": speakers}

# --- Vocabulary Endpoints ---
VOCABULARY = [
    {"bakhtiari": "او", "persian": "آب", "english": "Water"},
    {"bakhtiari": "نو / نون", "persian": "نان", "english": "Bread"},
    {"bakhtiari": "دا", "persian": "مادر", "english": "Mother"},
    {"bakhtiari": "بو / بوو", "persian": "پدر", "english": "Father"},
    {"bakhtiari": "حونه / حوه", "persian": "خانه", "english": "House"},
    {"bakhtiari": "دس", "persian": "دست", "english": "Hand"},
    {"bakhtiari": "شو", "persian": "شب", "english": "Night"},
    {"bakhtiari": "روز", "persian": "روز", "english": "Day"},
    {"bakhtiari": "بارو / بارون", "persian": "باران", "english": "Rain"},
    {"bakhtiari": "دار / درخت", "persian": "درخت", "english": "Tree"},
    {"bakhtiari": "سی / سگ", "persian": "سگ", "english": "Dog"},
    {"bakhtiari": "خردن", "persian": "خوردن", "english": "To eat"},
    {"bakhtiari": "رهدن / ردن", "persian": "رفتن", "english": "To go"},
    {"bakhtiari": "اویدن / اودن", "persian": "آمدن", "english": "To come"},
    {"bakhtiari": "گدن / گودن", "persian": "گفتن", "english": "To say"},
    {"bakhtiari": "تشنه / تسنه", "persian": "تشنه", "english": "Thirsty"},
    {"bakhtiari": "گسنه", "persian": "گرسنه", "english": "Hungry"},
    {"bakhtiari": "تیت", "persian": "توت‌فرنگی", "english": "Strawberry"},
    {"bakhtiari": "صاوین", "persian": "صابون", "english": "Soap"},
    {"bakhtiari": "تماته", "persian": "گوجه‌فرنگی", "english": "Tomato"},
    {"bakhtiari": "یخدو", "persian": "یخچال", "english": "Refrigerator"},
    {"bakhtiari": "کوش / پوزار", "persian": "کفش", "english": "Shoe"},
    {"bakhtiari": "بهون / لت", "persian": "سیاه‌چادر", "english": "Black tent"},
    {"bakhtiari": "قزقون", "persian": "دیگ مسی", "english": "Copper pot"},
    {"bakhtiari": "کمچه / قاشوق", "persian": "قاشق", "english": "Spoon"},
    {"bakhtiari": "چقو / چقون", "persian": "چاقو", "english": "Knife"},
    {"bakhtiari": "کلیت", "persian": "کلید", "english": "Key"},
    {"bakhtiari": "نیمدری", "persian": "پنجره", "english": "Window"},
    {"bakhtiari": "بالشت", "persian": "بالش", "english": "Pillow"},
    {"bakhtiari": "لحاف / لوحاف", "persian": "لحاف", "english": "Blanket"},
    {"bakhtiari": "دوشک", "persian": "تشک", "english": "Mattress"},
    {"bakhtiari": "شوتور / اشتر", "persian": "شتر", "english": "Camel"},
    {"bakhtiari": "قاطر", "persian": "قاطر", "english": "Mule"},
    {"bakhtiari": "چپش", "persian": "بز نر یک‌ساله", "english": "Yearling male goat"},
    {"bakhtiari": "کاوه", "persian": "بره یک‌ساله", "english": "Yearling sheep"},
    {"bakhtiari": "شیشک", "persian": "گوسفند ۶ ماهه تا ۱ ساله", "english": "6-month to 1-year sheep"},
    {"bakhtiari": "بیگ", "persian": "بزغاله", "english": "Kid"},
    {"bakhtiari": "کلار", "persian": "بزغاله ماده", "english": "Female kid"},
    {"bakhtiari": "دَرَک", "persian": "چوب بلوط", "english": "Oak wood"},
    {"bakhtiari": "دِلَک", "persian": "سپر / تکیه‌گاه", "english": "Shield / Support"},
    {"bakhtiari": "تال", "persian": "تار مو", "english": "Strand of hair"},
    {"bakhtiari": "مو", "persian": "مو", "english": "Hair"},
    {"bakhtiari": "یادگاری", "persian": "یادگاری", "english": "Keepsake"},
    {"bakhtiari": "سی", "persian": "برای", "english": "For"},
    {"bakhtiari": "تنگه", "persian": "تنگه", "english": "Gorge"},
    {"bakhtiari": "دَنگ", "persian": "سازه سنگی", "english": "Stone structure"},
    {"bakhtiari": "چَم", "persian": "رودخانه فصلی", "english": "Seasonal river"},
    {"bakhtiari": "کوه", "persian": "کوه", "english": "Mountain"},
    {"bakhtiari": "لیر", "persian": "خانه (کهن)", "english": "House (archaic)"},
    {"bakhtiari": "چوقا", "persian": "لباس سنتی مردان", "english": "Traditional men's cloak"},
]

@app.get("/vocabulary/")
def get_vocabulary(limit: int = Query(50, ge=1, le=500)):
    """Returns a list of Bakhtiari vocabulary words."""
    return {"status": "success", "count": len(VOCABULARY[:limit]), "data": VOCABULARY[:limit]}

@app.get("/vocabulary/search/")
def search_vocabulary(q: str = Query(..., min_length=1)):
    """Search vocabulary by Bakhtiari or Persian word."""
    q_lower = q.lower()
    results = [
        item for item in VOCABULARY
        if q_lower in item["bakhtiari"].lower() or q_lower in item["persian"].lower()
    ]
    return {"status": "success", "query": q, "count": len(results), "data": results}

# --- Proverbs Endpoint ---
@app.get("/proverbs/")
def get_proverbs():
    """Returns a list of Bakhtiari proverbs."""
    proverbs = [
        {"bakhtiari": "گله بی شون، گُرگی اِیبُو", "persian": "گله بدون چوپان گرگی می‌شود."},
        {"bakhtiari": "گوسينده دست گُرگ نیدن", "persian": "گوسفند را دست گرگ نمی‌دهند."},
        {"bakhtiari": "کار خُ کرد، چاره نکرد", "persian": "کار خود کرده را چاره نیست."},
        {"bakhtiari": "سی پیر گله ای می بوه", "persian": "سگ پیر سگ گله نمی‌شود."},
        {"bakhtiari": "شن بی کس، ارزن بی هالو", "persian": "بی‌کس و تنها در انبوه جمعیت."},
        {"bakhtiari": "کَه بی دُون", "persian": "کاه بدون دانه (حرف پوچ)."},
    ]
    return {"status": "success", "count": len(proverbs), "data": proverbs}

# --- Plant Vocabulary Endpoint ---
@app.get("/plant-vocabulary/")
def get_plant_vocabulary():
    """Returns vocabulary related to forest and plants."""
    plants = [
        {"bakhtiari": "دار دُو", "persian": "جنگل، بیشه", "english": "Forest"},
        {"bakhtiari": "دارِستُو", "persian": "جنگل، بیشه", "english": "Forest"},
        {"bakhtiari": "جَوَل", "persian": "جنگل؛ انبوه", "english": "Dense forest"},
        {"bakhtiari": "بلیت", "persian": "بلوط", "english": "Oak"},
        {"bakhtiari": "بن", "persian": "درخت سقز", "english": "Pistachio tree"},
        {"bakhtiari": "کنار", "persian": "درخت عناب", "english": "Jujube tree"},
        {"bakhtiari": "چِندار", "persian": "چنار", "english": "Plane tree"},
        {"bakhtiari": "کِرّه", "persian": "انجیر وحشی", "english": "Wild fig"},
        {"bakhtiari": "گِمو", "persian": "پوست درخت بلوط", "english": "Oak bark"},
        {"bakhtiari": "کوزِه", "persian": "کلاهک میوه بلوط", "english": "Acorn cap"},
        {"bakhtiari": "جِفت", "persian": "پوست داخلی بلوط", "english": "Inner oak bark"},
        {"bakhtiari": "رِبگِه", "persian": "مغز بلوط", "english": "Acorn kernel"},
    ]
    return {"status": "success", "count": len(plants), "data": plants}

# --- Statistics Endpoint ---
@app.get("/statistics/")
def get_statistics():
    """Returns project statistics."""
    return {
        "status": "success",
        "data": {
            "speakers": 23,
            "regions": 12,
            "vocabulary_entries": 1800,
            "verbs_conjugated": 33,
            "book_chapters": 33,
            "book_pages": 690,
            "scientific_references": 10,
            "branches": ["هفت‌لنگ", "چهارلنگ"],
            "license": "CC-BY-4.0",
            "glottolog": "bakh1245",
            "iso_639_3": "bqi",
        },
    }

# --- Health Check ---
@app.get("/health/")
def health_check():
    """Health check endpoint."""
    return {"status": "ok", "version": "2.0.0"}
