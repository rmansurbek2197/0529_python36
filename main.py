import tkinter as tk
from tkinter import messagebox
import requests
import json

class WeatherDashboard:
    def __init__(self, root):
        self.root = root
        self.root.title("Weather Dashboard")
        self.root.geometry("500x300")
        self.label = tk.Label(self.root, text="Enter city name:")
        self.label.pack()
        self.entry = tk.Entry(self.root)
        self.entry.pack()
        self.button = tk.Button(self.root, text="Get Weather", command=self.get_weather)
        self.button.pack()
        self.weather_label = tk.Label(self.root, text="")
        self.weather_label.pack()

    def get_weather(self):
        city = self.entry.get()
        api_key = "YOUR_API_KEY"
        base_url = f"http://api.openweathermap.org/data/2.5/weather?q={city}&appid={api_key}"
        response = requests.get(base_url)
        weather_data = response.json()
        if weather_data["cod"] == "404":
            messagebox.showerror("Error", "City not found")
        else:
            self.weather_label.config(text=f"Weather in {city}: {weather_data['weather'][0]['description']}")

def main():
    root = tk.Tk()
    weather_dashboard = WeatherDashboard(root)
    root.mainloop()

if __name__ == "__main__":
    main()

class NewsFeed:
    def __init__(self, root):
        self.root = root
        self.root.title("News Feed")
        self.root.geometry("500x300")
        self.label = tk.Label(self.root, text="Enter news source:")
        self.label.pack()
        self.entry = tk.Entry(self.root)
        self.entry.pack()
        self.button = tk.Button(self.root, text="Get News", command=self.get_news)
        self.button.pack()
        self.news_label = tk.Label(self.root, text="")
        self.news_label.pack()

    def get_news(self):
        source = self.entry.get()
        api_key = "YOUR_API_KEY"
        base_url = f"https://newsapi.org/v2/top-headlines?sources={source}&apiKey={api_key}"
        response = requests.get(base_url)
        news_data = response.json()
        if news_data["status"] == "ok":
            self.news_label.config(text=f"News from {source}: {news_data['articles'][0]['title']}")
        else:
            messagebox.showerror("Error", "News source not found")

def main_news():
    root = tk.Tk()
    news_feed = NewsFeed(root)
    root.mainloop()

if __name__ == "__main__":
    main()
    main_news()