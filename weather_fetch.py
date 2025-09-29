# src/weather_fetch.py
import aiohttp
import asyncio
from config.keys import OPENWEATHER_API_KEY

async def get_weather(session, lat, lon):
    url = f"https://api.openweathermap.org/data/2.5/weather?lat={lat}&lon={lon}&appid={OPENWEATHER_API_KEY}&units=metric"
    async with session.get(url) as response:
        data = await response.json()
        return {
            "temp": data["main"]["temp"],
            "desc": data["weather"][0]["description"],
            "wind": data["wind"]["speed"]
        }
