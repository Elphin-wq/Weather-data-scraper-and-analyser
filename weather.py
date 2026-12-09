import requests
import csv
import matplotlib.pyplot as plt

# =====================
# CONFIGURATION
# =====================

api_key = "YOUR_API_KEY"
city = "Coimbatore"

# OpenWeatherMap API URL
url = f"https://api.openweathermap.org/data/2.5/weather?q={city}&appid={api_key}&units=metric"

# =====================
# GET DATA FROM API
# =====================

response = requests.get(url)
data = response.json()

# Debug (VERY useful while learning)
print("Raw API Response:")
print(data)

# =====================
# ERROR HANDLING
# =====================

if data.get("cod") != 200:
    print("API Error Occurred ❌")
    print("Message:", data.get("message"))
    exit()

# =====================
# EXTRACT DATA
# =====================

temperature = data["main"]["temp"]
humidity = data["main"]["humidity"]
windspeed = data["wind"]["speed"]

# =====================
# PRINT DATA
# =====================

print("\nWeather Report for:", city)
print("Temperature:", temperature, "C")
print("Humidity:", humidity, "%")
print("Wind Speed:", windspeed, "m/s")

with open("weather_data.csv", "w", newline="") as file:
    writer = csv.writer(file)
    writer.writerow(["City", "Temperature", "Humidity", "Wind Speed"])
    writer.writerow([city, temperature, humidity, windspeed])

print("\nCSV file created successfully")

# =====================
# PLOT GRAPH
# =====================

x = ["Temperature", "Humidity", "Wind Speed"]
y = [temperature, humidity, windspeed]

plt.bar(x, y)

plt.title(f"Weather Report - {city}")
plt.ylabel("Values")

plt.show()
