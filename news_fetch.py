# src/news_fetch.py
import aiohttp
import asyncio
from config.keys import NEWS_API_KEY


async def fetch_news_alerts(session, city):
    url = f"https://newsapi.org/v2/everything?q={city}+flood+OR+cyclone+OR+storm+OR+tsunami&apiKey={NEWS_API_KEY}"
    async with session.get(url) as response:
        data = await response.json()
        return [article["title"] for article in data.get("articles", [])]
