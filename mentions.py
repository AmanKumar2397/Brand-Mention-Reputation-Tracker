from fastapi import APIRouter, Query
from typing import List, Optional
from app.models import Mention
from datetime import datetime, timedelta

router = APIRouter()

# In-memory store for demo; replace with Elasticsearch/Postgres in prod
MENTIONS = []

@router.get("/mentions", response_model=List[Mention])
async def get_mentions(q: Optional[str] = Query(None), source: Optional[str] = None, limit: int = 50):
    """Simple mentions query. Supports `q` (text search) and `source` filter."""
    results = MENTIONS
    if source:
        results = [m for m in results if m.source == source]
    if q:
        qlow = q.lower()
        results = [m for m in results if qlow in m.text.lower()]
    return results[:limit]

# Utility endpoint to add mention (used by connectors)
@router.post("/mentions")
async def add_mention(mention: Mention):
    MENTIONS.insert(0, mention)
    # keep only recent 1000 in demo
    if len(MENTIONS) > 1000:
        MENTIONS.pop()
    return {"status": "ok", "id": mention.id}
