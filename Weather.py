import requests
import tkinter as tk
from tkinter import messagebox

API_KEY = "YOUR_OPENWEATHERMAP_API_KEY"
BASE_URL = "http://api.openweathermap.org/data/2.5/weather?"

def get_weather(city):
    complete_url = f"{BASE_URL}q={city}&appid={API_KEY}&units=metric" # units=metric for Celsius
    response = requests.get(complete_url)
    data = response.json()

    if data["cod"] != "404":
        main = data["main"]
        weather = data["weather"][0]
        temperature = main["temp"]
        humidity = main["humidity"]
        description = weather["description"]
        return f"Temperature: {temperature}°C\nHumidity: {humidity}%\nDescription: {description.capitalize()}"
    else:
        return "City Not Found!"

def show_weather():
    city = city_entry.get()
    if city:
        weather_info = get_weather(city)
        result_label.config(text=weather_info)
    else:
        messagebox.showwarning("Input Error", "Please enter a city name.")

# Create the main window
root = tk.Tk()
root.title("Weather App")

# Create widgets
city_label = tk.Label(root, text="Enter City:")
city_label.pack(pady=10)

city_entry = tk.Entry(root, width=30)
city_entry.pack(pady=5)

check_button = tk.Button(root, text="Get Weather", command=show_weather)
check_button.pack(pady=10)

result_label = tk.Label(root, text="", wraplength=300)
result_label.pack(pady=10)

root.mainloop()
