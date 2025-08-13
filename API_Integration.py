import requests
import matplotlib.pyplot as plt

# List of cities
cities = ["Ahmedabad", "Mumbai", "Surat", "Delhi"]
api_key = "05a6158e1ebed479f6940671bc819f37"
temperatures = []

# Fetch temperature for each city
for city in cities:
    url = f"http://api.openweathermap.org/data/2.5/weather?q={city}&appid={api_key}&units=metric"
    response = requests.get(url)
    data = response.json()

    if response.status_code == 200:
        temp = data["main"]["temp"]
        temperatures.append(temp)
    else:
        print(f"Failed to fetch data for {city}: {data.get('message', 'Unknown error')}")
        temperatures.append(None)  # For alignment in chart

# Filter out cities where data couldn't be fetched
valid_cities = [city for city, temp in zip(cities, temperatures) if temp is not None]
valid_temps = [temp for temp in temperatures if temp is not None]

# Create bar chart
plt.figure(figsize=(8, 5))
bars = plt.bar(valid_cities, valid_temps, color='skyblue')

# Add temperature labels
for bar, temp in zip(bars, valid_temps):
    plt.text(bar.get_x() + bar.get_width()/2, bar.get_height() + 0.5,
             f"{temp:.1f}°C", ha='center', fontsize=10)

# Add labels and title
plt.ylabel("Temperature (°C)")
plt.title("Current Temperatures in Indian Cities")
plt.tight_layout()
plt.show()
