# src/twitter_fetch.py
import aiohttp
import asyncio
from config.keys import TWITTER_BEARER_TOKEN


async def fetch_twitter_alerts(session, city, limit=10):
    url = "https://api.twitter.com/2/tweets/search/recent"
    headers = {"Authorization": f"Bearer {TWITTER_BEARER_TOKEN}"}
    params = {
        "query": f"{city} (flood OR cyclone OR tsunami OR storm OR rain) -is:retweet lang:en",
        "max_results": limit
    }
    async with session.get(url, headers=headers, params=params) as response:
        data = await response.json()
        return [tweet["text"] for tweet in data.get("data", [])]
