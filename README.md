# Weather Data Scraper & Analyzer

A simple Python project that fetches real-time weather data using the OpenWeatherMap API and analyzes it using basic Python libraries. The project also stores the data in a CSV file and visualizes it using a bar chart.

---

##  Intern Details
- **Intern ID:** CITS1605

---

## Features
- Fetch live weather data from API
- Extract temperature, humidity, and wind speed
- Store data in a CSV file
- Visualize weather data using a bar chart

---

## Tech Stack
- Python 3.x
- requests (for API calls)
- matplotlib (for visualization)
- csv (built-in module)

---

## API Used
This project uses the **OpenWeatherMap API**

🔗 Website: https://openweathermap.org/

### Steps to get API key:
1. Sign up here: https://home.openweathermap.org/users/sign_up  
2. Go to API keys section: https://home.openweathermap.org/api_keys  
3. Copy your API key  
4. Replace it in `weather.py`:

```python
api_key = "YOUR_API_KEY"
