"""KrishiMitra: illustrative weather-to-advisory prototype.

This demo uses manually entered sample data. It does not fetch live forecasts
and its suggestions are not validated agricultural recommendations.
"""

sample_weather = {
    "temperature_c": 34,
    "humidity_percent": 78,
    "rain_probability_percent": 85,
    "wind_speed_kmh": 18,
}


def generate_advisory(weather: dict) -> list[str]:
    """Return simple demonstration messages from weather measurements."""
    messages = []

    rain_chance = weather.get("rain_probability_percent", 0)
    temperature = weather.get("temperature_c", 0)
    humidity = weather.get("humidity_percent", 0)
    wind_speed = weather.get("wind_speed_kmh", 0)

    if rain_chance >= 70:
        messages.append(
            "High chance of rain: review irrigation plans and check field drainage."
        )
    elif rain_chance <= 20:
        messages.append(
            "Low chance of rain: check soil moisture before deciding whether irrigation is needed."
        )

    if temperature >= 35:
        messages.append(
            "High temperature: monitor crops for heat stress and check soil moisture."
        )

    if humidity >= 80:
        messages.append(
            "High humidity: monitor crops for conditions that may encourage plant disease."
        )

    if wind_speed >= 30:
        messages.append(
            "Strong winds may occur: check whether vulnerable plants or structures need attention."
        )

    if not messages:
        messages.append(
            "No threshold-based notice from this demo. Continue normal field observation."
        )

    return messages


if __name__ == "__main__":
    print("KrishiMitra — Sample Agricultural Weather Advisory")
    print("-" * 48)
    for key, value in sample_weather.items():
        print(f"{key.replace('_', ' ').title()}: {value}")
    print("\nAdvisory:")
    for item in generate_advisory(sample_weather):
        print(f"- {item}")
