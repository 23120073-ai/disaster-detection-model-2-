# src/ocean_fetch.py
import aiohttp

# 🌀 Tsunami alerts from INCOIS
async def fetch_incois_tsunami(session):
    url = "https://tsunami.incois.gov.in/TEWS/searlywarnings.jsp"

    import ssl
    ssl_context = ssl.create_default_context()
    ssl_context.check_hostname = False
    ssl_context.verify_mode = ssl.CERT_NONE

    async with session.get(url, ssl=ssl_context) as response:
        html = await response.text()
        # rest of your scraping code...



# 🌊 High tide detection from NOAA
async def fetch_noaa_tide(session, station_id):
    url = f"https://api.tidesandcurrents.noaa.gov/api/prod/datagetter?station={station_id}&product=predictions&datum=MLLW&units=metric&time_zone=GMT&format=json"
    async with session.get(url) as response:
        if response.status == 200:
            data = await response.json()
            for prediction in data.get("data", []):
                if prediction["type"] == "H" and float(prediction["value"]) > 2.0:  # Example threshold
                    return True
            return False
        else:
            return False

