import os
import requests
from flask import Flask, render_template, request
from dotenv import load_dotenv

load_dotenv()
app = Flask(__name__)

API_KEY = os.getenv("WEATHER_API_KEY")

@app.route('/', methods=['GET', 'POST'])
def index():
    weather_data = None
    if request.method == 'POST':
        city = request.form.get('city')
        # We fetch "metric" for Celsius, "imperial" for Fahrenheit
        url = f"http://api.openweathermap.org/data/2.5/weather?q={city}&units=metric&appid={API_KEY}"
        
        response = requests.get(url).json()
        
        if response.get('cod') == 200:
            weather_data = {
                'city': response['name'],
                'country': response['sys']['country'],
                'temp': round(response['main']['temp']),
                'desc': response['weather'][0]['description'].title(),
                'icon': response['weather'][0]['icon'],
                'humidity': response['main']['humidity'],
                'wind': response['wind']['speed'],
                'pressure': response['main']['pressure'],
                'feels_like': round(response['main']['feels_like']),
                'sunrise': response['sys']['sunrise'], # Unix format
            }
        else:
            weather_data = {'error': "City not found. Try again!"}

    return render_template('index.html', weather=weather_data)

if __name__ == '__main__':
    app.run(debug=True)