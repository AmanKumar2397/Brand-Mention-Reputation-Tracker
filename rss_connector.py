import asyncio
import aiohttp
import xml.etree.ElementTree as ET
from datetime import datetime
from app.api.mentions import add_mention
from app.models import Mention, Author, Sentiment

async def fetch_rss_and_emit(session, url, brand_keyword="brand"):
    async with session.get(url) as resp:
        text = await resp.text()
    root = ET.fromstring(text)
    for item in root.findall('.//item'):
        title = item.find('title').text if item.find('title') is not None else ''
        link = item.find('link').text if item.find('link') is not None else ''
        description = item.find('description').text if item.find('description') is not None else ''
        content = f"{title}\n{description}"
        if brand_keyword.lower() in content.lower():
            mention = Mention(
                source='rss',
                source_url=link,
                author=Author(id=None, username=None),
                text=content,
                timestamp=datetime.utcnow(),
                sentiment=Sentiment(label='neutral', score=0.5),
            )
            # For demo we'll call the router function directly
            await add_mention(mention)

async def run_rss_poller(urls, brand_keyword='brand'):
    async with aiohttp.ClientSession() as session:
        while True:
            tasks = [fetch_rss_and_emit(session, u, brand_keyword) for u in urls]
            await asyncio.gather(*tasks)
            await asyncio.sleep(60)
