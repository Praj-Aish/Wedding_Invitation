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


ROOT_DIR = Path(__file__).parent
load_dotenv(ROOT_DIR / '.env')

mongo_url = os.environ['MONGO_URL']
client = AsyncIOMotorClient(mongo_url)
db = client[os.environ['DB_NAME']]

ADMIN_KEY = os.environ.get('ADMIN_KEY', 'panda-admin-2026')

app = FastAPI()
api_router = APIRouter(prefix="/api")


# ---------- Helpers ----------
def now_iso() -> str:
    return datetime.now(timezone.utc).isoformat()


def require_admin(x_admin_key: Optional[str]) -> None:
    if not x_admin_key or x_admin_key != ADMIN_KEY:
        raise HTTPException(status_code=status.HTTP_401_UNAUTHORIZED, detail="Invalid admin key")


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
    attending: str  # "yes" | "no" | "maybe"
    guests: int = 1
    event: str = "both"  # "wedding" | "reception" | "both"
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


# ---------- Seed data ----------
SEED_STORIES = [
    {"year": "2020", "title": "How We Met", "body": "A chance encounter on an ordinary day — two paths finally crossing. (Edit me with your real story ✨)", "image": "https://images.unsplash.com/photo-1708127851887-98a0c1d9c677?crop=entropy&cs=srgb&fm=jpg&ixid=M3w4NjA1NDh8MHwxfHNlYXJjaHwzfHxyb21hbnRpYyUyMHdlZGRpbmclMjBjb3VwbGUlMjBjaW5lbWF0aWN8ZW58MHx8fHwxNzc3NTMyODQ2fDA&ixlib=rb-4.1.0&q=85", "order": 0},
    {"year": "2021", "title": "Our First Date", "body": "Long conversations, quiet laughter, and the gentle realisation that this was the beginning of something timeless.", "image": "https://images.unsplash.com/photo-1749309610872-af16692c5ca7?crop=entropy&cs=srgb&fm=jpg&ixid=M3w4NjA1OTV8MHwxfHNlYXJjaHwyfHxsdXh1cnklMjB3ZWRkaW5nJTIwZGVjb3IlMjBidXJndW5keXxlbnwwfHx8fDE3Nzc1MzI4NDZ8MA&ixlib=rb-4.1.0&q=85", "order": 1},
    {"year": "2023", "title": "Falling In Love", "body": "Tiny everyday moments — coffees, late night drives, shared dreams — quietly turning into forever.", "image": "https://images.unsplash.com/photo-1604763034855-0ab9a64ce48b?crop=entropy&cs=srgb&fm=jpg&ixid=M3w4NjA1NDh8MHwxfHNlYXJjaHw0fHxyb21hbnRpYyUyMHdlZGRpbmclMjBjb3VwbGUlMjBjaW5lbWF0aWN8ZW58MHx8fHwxNzc3NTMyODQ2fDA&ixlib=rb-4.1.0&q=85", "order": 2},
    {"year": "2025", "title": "The Proposal", "body": "On an evening painted in gold, one question — one yes — and a lifetime opened up before us.", "image": "https://images.unsplash.com/photo-1614972216471-a1e9f7d50048?crop=entropy&cs=srgb&fm=jpg&ixid=M3w4NjAzMzJ8MHwxfHNlYXJjaHwxfHx3ZWRkaW5nJTIwcmluZ3MlMjBjaW5lbWF0aWN8ZW58MHx8fHwxNzc3NTMyODQ2fDA&ixlib=rb-4.1.0&q=85", "order": 3},
    {"year": "2026", "title": "#PandA Begins ❤️", "body": "On 13 May 2026, two stories become one. Forever, witnessed by the people we love most.", "image": "https://images.unsplash.com/photo-1771099077123-e9795202de0c?crop=entropy&cs=srgb&fm=jpg&ixid=M3w4NjA1OTV8MHwxfHNlYXJjaHwxfHxsdXh1cnklMjB3ZWRkaW5nJTIwZGVjb3IlMjBidXJndW5keXxlbnwwfHx8fDE3Nzc1MzI4NDZ8MA&ixlib=rb-4.1.0&q=85", "order": 4},
]

SEED_GALLERY = [
    "https://images.unsplash.com/photo-1767333586238-5fe2e8e62b0e?crop=entropy&cs=srgb&fm=jpg&ixid=M3w4NjA1NDh8MHwxfHNlYXJjaHwxfHxyb21hbnRpYyUyMHdlZGRpbmclMjBjb3VwbGUlMjBjaW5lbWF0aWN8ZW58MHx8fHwxNzc3NTMyODQ2fDA&ixlib=rb-4.1.0&q=85",
    "https://images.unsplash.com/photo-1604763034855-0ab9a64ce48b?crop=entropy&cs=srgb&fm=jpg&ixid=M3w4NjA1NDh8MHwxfHNlYXJjaHw0fHxyb21hbnRpYyUyMHdlZGRpbmclMjBjb3VwbGUlMjBjaW5lbWF0aWN8ZW58MHx8fHwxNzc3NTMyODQ2fDA&ixlib=rb-4.1.0&q=85",
    "https://images.pexels.com/photos/13045662/pexels-photo-13045662.jpeg?auto=compress&cs=tinysrgb&dpr=2&h=650&w=940",
    "https://images.pexels.com/photos/32763270/pexels-photo-32763270.jpeg?auto=compress&cs=tinysrgb&dpr=2&h=650&w=940",
    "https://images.unsplash.com/photo-1767050179711-a8401bd02be9?crop=entropy&cs=srgb&fm=jpg&ixid=M3w4NjA1OTV8MHwxfHNlYXJjaHwzfHxsdXh1cnklMjB3ZWRkaW5nJTIwZGVjb3IlMjBidXJndW5keXxlbnwwfHx8fDE3Nzc1MzI4NDZ8MA&ixlib=rb-4.1.0&q=85",
    "https://images.unsplash.com/photo-1754078040303-ecf2272a19f5?crop=entropy&cs=srgb&fm=jpg&ixid=M3w4NjAzMzJ8MHwxfHNlYXJjaHw0fHx3ZWRkaW5nJTIwcmluZ3MlMjBjaW5lbWF0aWN8ZW58MHx8fHwxNzc3NTMyODQ2fDA&ixlib=rb-4.1.0&q=85",
    "https://images.unsplash.com/photo-1771099077123-e9795202de0c?crop=entropy&cs=srgb&fm=jpg&ixid=M3w4NjA1OTV8MHwxfHNlYXJjaHwxfHxsdXh1cnklMjB3ZWRkaW5nJTIwZGVjb3IlMjBidXJndW5keXxlbnwwfHx8fDE3Nzc1MzI4NDZ8MA&ixlib=rb-4.1.0&q=85",
    "https://images.unsplash.com/photo-1578651559711-702a7e986be5?crop=entropy&cs=srgb&fm=jpg&ixid=M3w4NjAzMzJ8MHwxfHNlYXJjaHwyfHx3ZWRkaW5nJTIwcmluZ3MlMjBjaW5lbWF0aWN8ZW58MHx8fHwxNzc3NTMyODQ2fDA&ixlib=rb-4.1.0&q=85",
    "https://images.unsplash.com/photo-1708127851887-98a0c1d9c677?crop=entropy&cs=srgb&fm=jpg&ixid=M3w4NjA1NDh8MHwxfHNlYXJjaHwzfHxyb21hbnRpYyUyMHdlZGRpbmclMjBjb3VwbGUlMjBjaW5lbWF0aWN8ZW58MHx8fHwxNzc3NTMyODQ2fDA&ixlib=rb-4.1.0&q=85",
    "https://images.unsplash.com/photo-1749309610872-af16692c5ca7?crop=entropy&cs=srgb&fm=jpg&ixid=M3w4NjA1OTV8MHwxfHNlYXJjaHwyfHxsdXh1cnklMjB3ZWRkaW5nJTIwZGVjb3IlMjBidXJndW5keXxlbnwwfHx8fDE3Nzc1MzI4NDZ8MA&ixlib=rb-4.1.0&q=85",
    "https://images.unsplash.com/photo-1614972216471-a1e9f7d50048?crop=entropy&cs=srgb&fm=jpg&ixid=M3w4NjAzMzJ8MHwxfHNlYXJjaHwxfHx3ZWRkaW5nJTIwcmluZ3MlMjBjaW5lbWF0aWN8ZW58MHx8fHwxNzc3NTMyODQ2fDA&ixlib=rb-4.1.0&q=85",
]


@app.on_event("startup")
async def seed_defaults():
    if await db.stories.count_documents({}) == 0:
        docs = [StoryItem(**s).model_dump() for s in SEED_STORIES]
        if docs:
            await db.stories.insert_many(docs)
    if await db.gallery.count_documents({}) == 0:
        docs = [GalleryImage(url=u, order=i).model_dump() for i, u in enumerate(SEED_GALLERY)]
        if docs:
            await db.gallery.insert_many(docs)


# ---------- Routes ----------
@api_router.get("/")
async def root():
    return {"message": "PandA API", "wedding": "13 May 2026"}


@api_router.post("/admin/verify")
async def verify_admin(payload: dict):
    key = payload.get("key", "")
    if key != ADMIN_KEY:
        raise HTTPException(status_code=401, detail="Invalid admin key")
    return {"ok": True}


# ----- Stories -----
@api_router.get("/stories", response_model=List[StoryItem])
async def list_stories():
    docs = await db.stories.find({}, {"_id": 0}).sort("order", 1).to_list(100)
    return docs


@api_router.post("/stories", response_model=StoryItem)
async def create_story(item: StoryItemUpsert, x_admin_key: Optional[str] = Header(None)):
    require_admin(x_admin_key)
    new_item = StoryItem(**item.model_dump(exclude={"id"}))
    await db.stories.insert_one(new_item.model_dump())
    return new_item


@api_router.put("/stories/{item_id}", response_model=StoryItem)
async def update_story(item_id: str, item: StoryItemUpsert, x_admin_key: Optional[str] = Header(None)):
    require_admin(x_admin_key)
    update = item.model_dump(exclude={"id"})
    res = await db.stories.find_one_and_update(
        {"id": item_id}, {"$set": update}, return_document=True, projection={"_id": 0}
    )
    if not res:
        raise HTTPException(status_code=404, detail="Story not found")
    return res


@api_router.delete("/stories/{item_id}")
async def delete_story(item_id: str, x_admin_key: Optional[str] = Header(None)):
    require_admin(x_admin_key)
    res = await db.stories.delete_one({"id": item_id})
    if res.deleted_count == 0:
        raise HTTPException(status_code=404, detail="Story not found")
    return {"ok": True}


# ----- Gallery -----
@api_router.get("/gallery", response_model=List[GalleryImage])
async def list_gallery():
    docs = await db.gallery.find({}, {"_id": 0}).sort("order", 1).to_list(500)
    return docs


@api_router.post("/gallery", response_model=GalleryImage)
async def add_gallery(item: GalleryImageCreate, x_admin_key: Optional[str] = Header(None)):
    require_admin(x_admin_key)
    new_item = GalleryImage(**item.model_dump())
    await db.gallery.insert_one(new_item.model_dump())
    return new_item


@api_router.delete("/gallery/{item_id}")
async def delete_gallery(item_id: str, x_admin_key: Optional[str] = Header(None)):
    require_admin(x_admin_key)
    res = await db.gallery.delete_one({"id": item_id})
    if res.deleted_count == 0:
        raise HTTPException(status_code=404, detail="Image not found")
    return {"ok": True}


# ----- RSVP -----
@api_router.post("/rsvp", response_model=RSVP)
async def create_rsvp(payload: RSVPCreate):
    if payload.attending not in {"yes", "no", "maybe"}:
        raise HTTPException(status_code=400, detail="attending must be yes|no|maybe")
    if payload.event not in {"wedding", "reception", "both"}:
        raise HTTPException(status_code=400, detail="event must be wedding|reception|both")
    rsvp = RSVP(**payload.model_dump())
    await db.rsvps.insert_one(rsvp.model_dump())
    return rsvp


@api_router.get("/rsvp", response_model=List[RSVP])
async def list_rsvps(x_admin_key: Optional[str] = Header(None)):
    require_admin(x_admin_key)
    docs = await db.rsvps.find({}, {"_id": 0}).sort("created_at", -1).to_list(2000)
    return docs


# ----- Guest messages -----
@api_router.post("/messages", response_model=GuestMessage)
async def post_message(payload: GuestMessageCreate):
    if not payload.name.strip() or not payload.message.strip():
        raise HTTPException(status_code=400, detail="Name and message are required")
    if len(payload.message) > 600:
        raise HTTPException(status_code=400, detail="Message too long (max 600 chars)")
    msg = GuestMessage(name=payload.name.strip()[:60], message=payload.message.strip())
    await db.messages.insert_one(msg.model_dump())
    return msg


@api_router.get("/messages", response_model=List[GuestMessage])
async def list_messages(limit: int = Query(100, ge=1, le=500)):
    docs = await db.messages.find({"approved": True}, {"_id": 0}).sort("created_at", -1).to_list(limit)
    return docs


@api_router.delete("/messages/{msg_id}")
async def delete_message(msg_id: str, x_admin_key: Optional[str] = Header(None)):
    require_admin(x_admin_key)
    res = await db.messages.delete_one({"id": msg_id})
    if res.deleted_count == 0:
        raise HTTPException(status_code=404, detail="Message not found")
    return {"ok": True}


app.include_router(api_router)

app.add_middleware(
    CORSMiddleware,
    allow_credentials=True,
    allow_origins=os.environ.get('CORS_ORIGINS', '*').split(','),
    allow_methods=["*"],
    allow_headers=["*"],
)

logging.basicConfig(
    level=logging.INFO,
    format='%(asctime)s - %(name)s - %(levelname)s - %(message)s'
)
logger = logging.getLogger(__name__)


@app.on_event("shutdown")
async def shutdown_db_client():
    client.close()
