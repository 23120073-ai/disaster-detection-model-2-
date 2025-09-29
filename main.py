import asyncio
import aiohttp
from datetime import datetime
from data.cities import cities
from src.weather_fetch import get_weather
from src.twitter_fetch import fetch_twitter_alerts
from src.news_fetch import fetch_news_alerts
from src.fusion_engine import assess_risk
from src.map_generator import generate_map
from src.ocean_fetch import fetch_incois_tsunami, fetch_noaa_tide

# Helper function to explain why a city is in red/orange zone
def get_risk_reason(risk_level, weather, tweets, news):
    reasons = []
    
    if "rain" in weather["desc"].lower() or "storm" in weather["desc"].lower():
        reasons.append("Severe weather conditions")
    if tweets:
        reasons.append("Multiple social media alerts")
    if news:
        reasons.append("News reports indicate risks")

    if not reasons:
        reasons.append("Stable conditions observed")

    return "; ".join(reasons)

# main.py

async def process_city(session, city, lat, lon, tide_station):
    weather = await get_weather(session, lat, lon)
    weather["city"] = city  # Pass city name for tsunami check

    tweets = await fetch_twitter_alerts(session, city)
    news = await fetch_news_alerts(session, city)

    # Fetch ocean data
    tsunami_alerts = await fetch_incois_tsunami(session)
    high_tide = await fetch_noaa_tide(session, tide_station) if tide_station != 0 else False

    # Assess risk
    risk_level, reason = assess_risk(weather, tweets, news, tsunami_alerts, high_tide)

    last_updated = datetime.now().strftime("%Y-%m-%d %H:%M:%S")
    return (city, lat, lon, risk_level, weather["desc"], reason, last_updated)



async def main():
    results = []
    async with aiohttp.ClientSession() as session:
        # NEW – unpacking 4 values
        tasks = [process_city(session, city, lat, lon, station) for city, lat, lon, station in cities]

        results = await asyncio.gather(*tasks)

    map_file = generate_map(results)
    print(f"✅ Map generated: {map_file}")
    print("👉 Open it in your browser to see the alerts.")

if __name__ == "__main__":
    asyncio.run(main())
