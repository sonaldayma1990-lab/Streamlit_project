import streamlit as st
import requests

st.set_page_config(
    page_title="Weather App",layout="wide", )

st.title(' 🌤 Live Weather app')

api_key='2115e6c47bfd4de184255149263103'

base_Url = 'http://api.weatherapi.com/v1/current.json'

st.sidebar.header('settings')

unit = st.sidebar.selectbox('Temperature unit: ',['Celsius','Fahrenheit'])

days=st.sidebar.slider('Forcast days',min_value=1,max_value=7,value= 3 )

show_humidity = st.sidebar.checkbox('Show humidity', value= True)

show_wind = st.sidebar.checkbox('Show wind', value= True)

city =  st.text_input('Enter city name: ')

if st.button('Get weather') and city:

        url =f'{base_Url}/forecast.json?key={api_key}&q={city}&days={days}&aqi=no'

        r=requests.get(url)

        if r.status_code == 200:

            data=r.json()

            loc= data['location']['name']
            country = data['location']['country']
            temp= data['current']['temp_c']
            condition = data['current']['condition']['text']
            icon = 'http:' + data['current']['condition']['icon']
            humidity = data['current'] ['humidity']
            wind = data['current']['wind_kph']

            st.subheader(f'{loc},{country}')
            st.image(icon, width=80)

            col1,col2= st.columns(2)

            with col1:
                st.write(f'Temperature: {temp}{unit[0]}')

            with col2:
                st.write(f'condition: {condition}')


            if show_humidity:
                st.write(f'Humidity: {humidity}')

            if show_wind:
                st.write(f'Wind Speed: {wind} kph')

            st.markdown('------')

            st.header(f'{days},Days forecast')

            forecast_day= data['forecast']['forecastday']

            for day in forecast_day:
                date= day['date']
                if unit=='Celsius':
                    min_temp=day ['day']['mintemp_c']
                    max_temp=day ['day']['maxtemp_c']
                else:
                    min_temp=day['day']['mintemp_f']
                    max_temp=day['day']['maxtemp_f']

                cond = day['day']['condition']['text']
                icon = 'https:' + day['day']['condition']['icon']

                col1, col2, col3, col4 = st.columns([2, 2, 2, 2])

                with col1:
                    st.write(f' 📆  {date}')

                with col2:
                    st.image(icon, width=50)

                with col3:
                    st.write(f'min_temp: {min_temp}{unit[0]}')

                with col4:

                    st.write(f'max_temp: {max_temp}{unit[0]}')

                st.write(f'{cond}')

                st.markdown('------')

        else:
            st.error('city not found')



