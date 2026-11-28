# KrishiMitra — Smart Agricultural Weather & Crop Advisory

> A beginner-friendly agricultural weather assistant concept for farmers, with a focus on clear, actionable information.

## Overview
KrishiMitra aims to make weather information easier to understand and use in everyday farming. Instead of showing weather numbers alone, the system is designed to translate weather conditions into simple farming guidance.

## Problem
Farmers may have difficulty turning general weather forecasts into practical decisions about irrigation, rainfall preparation, and crop care. Information that is too technical or difficult to access can be less useful.

## Proposed Features
- Current weather: temperature, humidity, wind speed and rainfall.
- Multi-day forecast.
- Simple crop-specific advisory rules.
- Irrigation guidance based on rainfall forecasts.
- Weather-risk notices for heavy rain or extreme temperatures.
- Bangla-friendly interface as a planned feature.

## Current Prototype
The included Python file demonstrates a small rule-based advisory using sample weather data. It does **not** yet connect to a live weather service and is not agricultural advice validated by agronomists.

## Technology
- Python (prototype logic)
- Planned: Flask, HTML, CSS, JavaScript
- Planned: a weather API for live forecast data
- Planned: SQLite for saved locations and preferences

## Run the Prototype
```bash
python src/advisory.py
```

## Example Output
The program reads sample weather values and prints a short advisory. Change the values in `sample_weather` to test other conditions.

## Roadmap
1. Build a responsive dashboard.
2. Integrate a reliable weather API.
3. Add location search and saved farms.
4. Develop crop-specific rules with agricultural expert review.
5. Add Bangla language support and accessible UI.
6. Test recommendations against real local conditions.

## Limitations & Responsible Use
Weather forecasts can be uncertain. Recommendations in this prototype are illustrative only and should not replace local agricultural expertise. Crop advice must be reviewed and validated before real-world use.

## Project Status
`Concept + basic Python prototype`

## License
MIT — see `LICENSE`.
