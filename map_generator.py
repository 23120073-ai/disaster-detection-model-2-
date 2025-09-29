import folium

def generate_map(results):
    m = folium.Map(location=[20.5937, 78.9629], zoom_start=5)

    for city, lat, lon, risk, desc, reason, last_updated in results:
        if risk == "low":
            color = "green"
        elif risk == "medium":
            color = "orange"
        else:
            color = "red"

        popup_text = f"""
        <b>{city}</b><br>
        🌦 Weather: {desc}<br>
        ⚠ Risk Level: {risk.upper()}<br>
        📌 Reason: {reason}<br>
        ⏰ Last Updated: {last_updated}
        """

        folium.CircleMarker(
            location=[lat, lon],
            radius=10,
            color=color,
            fill=True,
            fill_color=color,
            popup=folium.Popup(popup_text, max_width=300)
        ).add_to(m)

    file_path = "disaster_map.html"
    m.save(file_path)
    return file_path
