# Project Proposal: KrishiMitra

## 1. Project Title
KrishiMitra — Smart Agricultural Weather & Crop Advisory System

## 2. Background
Weather conditions influence irrigation, field preparation, crop protection, and harvesting. A simple digital tool can help farmers interpret weather information in a practical and accessible way.

## 3. Problem Statement
General-purpose weather applications provide forecasts, but they may not explain what those forecasts mean for everyday farming activities. Users with limited digital experience may also find technical weather information difficult to interpret.

## 4. Aim
To design a simple, accessible system that presents local weather information alongside understandable, rule-based agricultural guidance.

## 5. Objectives
- Present current weather and forecast information.
- Translate selected weather conditions into basic farming suggestions.
- Highlight potentially disruptive weather conditions.
- Design an interface suitable for beginner-level users.
- Explore Bangla-language support.

## 6. Intended Users
Small-scale farmers, agricultural learners, and field support personnel.

## 7. Proposed Functional Requirements
- FR-01: The user can view current weather information for a selected location.
- FR-02: The user can view a multi-day forecast.
- FR-03: The system can display basic advisory messages based on weather inputs.
- FR-04: The system can highlight heavy-rain and high-temperature conditions.
- FR-05: The user can select a crop category (planned).
- FR-06: The interface can display information in simple language (Bangla support planned).

## 8. Proposed Non-Functional Requirements
- Usable on low-cost mobile devices.
- Clear and readable interface.
- Graceful handling of unavailable weather data.
- Basic privacy protection for saved locations.
- Maintainable and modular code.

## 9. Proposed Technology
Python, Flask, HTML, CSS, JavaScript, SQLite, and a weather data API.

## 10. Scope & Limitations
The initial prototype uses sample data and illustrative rules. Live forecasts, validated crop models, and expert-reviewed recommendations are future work. The system will not claim to replace professional agricultural advice.

## 11. Expected Outcome
A demonstrable prototype showing how weather data can be presented in a farmer-friendly format, with a clear path toward a more complete web application.

## 12. Development Phases
1. Requirements and interface planning.
2. Weather data integration.
3. Advisory rule design.
4. Frontend and backend implementation.
5. Testing with sample scenarios.
6. Review with agricultural stakeholders.
