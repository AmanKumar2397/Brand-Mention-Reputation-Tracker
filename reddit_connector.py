import asyncio
import httpx
from app.api.mentions import add_mention
from app.models import Mention, Author, Sentiment
from datetime import datetime

PUSHSHIFT_SEARCH = "https://api.pushshift.io/reddit/search/submission/"

async def poll_reddit_for_brand(brand_keyword, subreddit=None):
    params = {"q": brand_keyword, "size": 10}
    if subreddit:
        params['subreddit'] = subreddit
    async with httpx.AsyncClient() as client:
        while True:
            r = await client.get(PUSHSHIFT_SEARCH, params=params, timeout=20)
            data = r.json().get('data', [])
            for item in data:
                text = item.get('title', '') + '\n' + item.get('selftext', '')
                mention = Mention(
                    source='reddit',
                    source_url=item.get('full_link'),
                    author=Author(id=item.get('author'), username=item.get('author')),
                    text=text,
                    timestamp=datetime.utcfromtimestamp(item.get('created_utc', 0)),
                    sentiment=Sentiment(label='neutral', score=0.5)
                )
                await add_mention(mention)
            await asyncio.sleep(30)
