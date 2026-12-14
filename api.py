
from fastapi import FastAPI, HTTPException
from fastapi.middleware.cors import CORSMiddleware
from typing import List
import json

app = FastAPI(
    title="Bakhtiari Dictionary API",
    description="API for accessing the Bakhtiari language corpus and speaker data.",
    version="1.0.0"
)

# Allow cross-origin requests (CORS)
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
        "documentation": "/docs",
        "project": "Comprehensive Dictionary of the Bakhtiari Dialect",
        "license": "CC-BY-4.0"
    }

# --- Vocabulary Endpoints ---
@app.get("/vocabulary/")
def get_vocabulary():
    """Returns a sample list of Bakhtiari vocabulary words."""
    # در اینجا می‌توانید فایل‌های JSON واقعی خود را فراخوانی کنید
    sample_data = [
        {"bakhtiari": "هورژین", "persian": "خورجین", "english": "saddlebag"},
        {"bakhtiari": "وریس", "persian": "طناب", "english": "rope"},
        {"bakhtiari": "بلوط", "persian": "بلوط", "english": "oak"}
    ]
    return {"status": "success", "data": sample_data}

# --- Speaker Endpoints ---
@app.get("/speakers/")
def get_speakers():
    """Returns the list of 23 documented speakers."""
    # داده‌های نمونه (شما می‌توانید این داده‌ها را با اطلاعات واقعی جایگزین کنید)
    speakers = [
        {"id": "SPK-01", "name": "فرهاد امانی بابادی", "region": "کوهرنگ", "gender": "M"},
        {"id": "SPK-02", "name": "سجاد رئیسی", "region": "کوهرنگ", "gender": "M"},
        # ... سایر گویشوران
    ]
    return {"status": "success", "count": 23, "data": speakers}

# --- Statistics Endpoint ---
@app.get("/stats/")
def get_stats():
    """Returns project statistics."""
    return {
        "speakers": 23,
        "vocabulary_entries": 1800,
        "regions": 12,
        "chapters": 33
    }
