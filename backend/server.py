from fastapi import FastAPI, APIRouter, Header, HTTPException, status, Query
from dotenv import load_dotenv
from starlette.middleware.cors import CORSMiddleware
from motor.motor_asyncio import AsyncIOMotorClient
import os
import logging
from pathlib import Path
from pydantic import BaseModel, Field, ConfigDict, EmailStr
from typing import List, Optional
import uuid
from datetime import datetime, timezone

# ---------- Setup ----------
ROOT_DIR = Path(__file__).parent
load_dotenv(ROOT_DIR / ".env")

mongo_url = os.environ.get("MONGO_URL", "")
db_name = os.environ.get("DB_NAME", "wedding")

client = AsyncIOMotorClient(mongo_url) if mongo_url else None
db = client[db_name] if client else None

ADMIN_KEY = os.environ.get("ADMIN_KEY", "panda-admin-2026")

app = FastAPI()
api_router = APIRouter(prefix="/api")

# ---------- Helpers ----------
def now_iso() -> str:
    return datetime.now(timezone.utc).isoformat()

def require_admin(x_admin_key: Optional[str]) -> None:
    if not x_admin_key or x_admin_key != ADMIN_KEY:
        raise HTTPException(status_code=401, detail="Invalid admin key")

def ensure_db():
    if db is None:
        raise HTTPException(status_code=500, detail="Database not connected")

# ---------- Models ----------
class StoryItem(BaseModel):
    model_config = ConfigDict(extra="ignore")
    id: str = Field(default_factory=lambda: str(uuid.uuid4()))
    year: str
    title: str
    body: str
    image: str
    order: int = 0

class StoryItemUpsert(BaseModel):
    id: Optional[str] = None
    year: str
    title: str
    body: str
    image: str
    order: int = 0

class GalleryImage(BaseModel):
    model_config = ConfigDict(extra="ignore")
    id: str = Field(default_factory=lambda: str(uuid.uuid4()))
    url: str
    caption: Optional[str] = None
    order: int = 0
    created_at: str = Field(default_factory=now_iso)

class GalleryImageCreate(BaseModel):
    url: str
    caption: Optional[str] = None
    order: int = 0

class RSVP(BaseModel):
    model_config = ConfigDict(extra="ignore")
    id: str = Field(default_factory=lambda: str(uuid.uuid4()))
    name: str
    email: Optional[str] = None
    phone: Optional[str] = None
    attending: str
    guests: int = 1
    event: str = "both"
    note: Optional[str] = None
    created_at: str = Field(default_factory=now_iso)

class RSVPCreate(BaseModel):
    name: str
    email: Optional[EmailStr] = None
    phone: Optional[str] = None
    attending: str
    guests: int = 1
    event: str = "both"
    note: Optional[str] = None

class GuestMessage(BaseModel):
    model_config = ConfigDict(extra="ignore")
    id: str = Field(default_factory=lambda: str(uuid.uuid4()))
    name: str
    message: str
    approved: bool = True
    created_at: str = Field(default_factory=now_iso)

class GuestMessageCreate(BaseModel):
    name: str
    message: str

# ---------- Seed ----------
SEED_GALLERY = [
    "https://images.unsplash.com/photo-1604763034855-0ab9a64ce48b",
    "https://images.unsplash.com/photo-1578651559711-702a7e986be5",
]

@app.on_event("startup")
async def seed_defaults():
    if client is None:
        print("⚠️ No MongoDB configured")
        return

    try:
        await client.admin.command("ping")

        if await db.gallery.count_documents({}) == 0:
            docs = [
                GalleryImage(url=u, order=i).model_dump()
                for i, u in enumerate(SEED_GALLERY)
            ]
            await db.gallery.insert_many(docs)

        print("✅ MongoDB connected & seeded")

    except Exception as e:
        print(f"⚠️ MongoDB not connected: {e}")

# ---------- Routes ----------
@api_router.get("/")
async def root():
    return {"message": "PandA API", "wedding": "13 May 2026"}

# ----- Gallery -----
@api_router.get("/gallery", response_model=List[GalleryImage])
async def list_gallery():
    ensure_db()
    docs = await db.gallery.find({}, {"_id": 0}).sort("order", 1).to_list(500)
    return docs

@api_router.post("/gallery", response_model=GalleryImage)
async def add_gallery(item: GalleryImageCreate, x_admin_key: Optional[str] = Header(None)):
    ensure_db()
    require_admin(x_admin_key)
    new_item = GalleryImage(**item.model_dump())
    await db.gallery.insert_one(new_item.model_dump())
    return new_item

# ----- RSVP -----
@api_router.post("/rsvp", response_model=RSVP)
async def create_rsvp(payload: RSVPCreate):
    ensure_db()

    if payload.attending not in {"yes", "no", "maybe"}:
        raise HTTPException(400, "Invalid attending")

    rsvp = RSVP(**payload.model_dump())
    await db.rsvps.insert_one(rsvp.model_dump())
    return rsvp

# ----- Messages -----
@api_router.post("/messages", response_model=GuestMessage)
async def post_message(payload: GuestMessageCreate):
    ensure_db()

    if not payload.name.strip() or not payload.message.strip():
        raise HTTPException(400, "Name & message required")

    msg = GuestMessage(
        name=payload.name.strip(),
        message=payload.message.strip()
    )

    await db.messages.insert_one(msg.model_dump())
    return msg

@api_router.get("/messages", response_model=List[GuestMessage])
async def list_messages(limit: int = Query(100, ge=1, le=500)):
    ensure_db()
    docs = await db.messages.find({}, {"_id": 0}).sort("created_at", -1).to_list(limit)
    return docs

# ---------- App ----------
app.include_router(api_router)

app.add_middleware(
    CORSMiddleware,
    allow_credentials=True,
    allow_origins=os.environ.get("CORS_ORIGINS", "*").split(","),
    allow_methods=["*"],
    allow_headers=["*"],
)

logging.basicConfig(level=logging.INFO)

@app.on_event("shutdown")
async def shutdown_db():
    if client:
        client.close()