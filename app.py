import streamlit as st
import requests
from dotenv import load_dotenv
import os

load_dotenv()

st.set_page_config(page_title='Weather App',page_icon='⛅')

API_KEY =  os.getenv('WEATHER_API_KEY') #"06675117c5aa657df4db292f7ca8264d" if we don't put this here it will take automatically from .env file

st.title('Weather App ⛅')

st.write('Enter the city name and click the button to fetch the Weather Data')

city = st.text_input('Enter the city name')

API_URL=f"https://api.openweathermap.org/data/2.5/weather?q={city}&appid={API_KEY}&units=metric"

if(st.button('Fetch Weather Data')):
    response = requests.get(API_URL)
    if(response.status_code == 200):
    #print(response.status_code)
        data = response.json()
        st.success("Weather Data Fetched Successfully")        
        #Fetch the weather detail in variables
        temperature = data['main']['temp'] #[branch][subbranch]
        humidity = data['main']['humidity']
        wind_speed = data['wind']['speed']
        weather = data['weather'][0]['main']  # it is in the form of list therefore we need to go to list[]-->index{}-->dictionary
        name = data['name']
        country = data['sys']['country']
        
        st.subheader(f'Weather for {name}, {country}')
        
        col1, col2 = st.columns(2)
        col3, col4 = st.columns(2)
        col1.metric('Temperature🌡️', f'{temperature}°C')
        col2.metric('Humidity💦', f'{humidity}%')    
        col3.metric('Wind Speed🍃', f'{wind_speed}m/s')    
        col4.metric('Weather🌞', f'{weather}')    
        
    else:
        st.error('Invalid City Name')    