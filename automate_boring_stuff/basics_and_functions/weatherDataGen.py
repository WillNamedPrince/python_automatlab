import random


def get_random_weather_data():

    weather = {}

    temp = random.randint(-50,50)
    feels_like = random.randint(temp-10, temp+10)
    humidity = random.randint(0,100)
    pressure = random.randint(990,1010)

    weather['temp'] = temp
    weather['feels_like'] = feels_like
    weather['humidity'] = humidity
    weather['pressure'] = pressure

    return weather



def get_average_temp(weather_data):
    total = 0
    for i in weather_data:
        total += i['temp']
    avg = total/len(weather_data)
    print(f"Average Temp : {avg}  ")
    

data = []


for i in range(10):
    data.append(get_random_weather_data())

for i in data:
    print(i)
    
get_average_temp(data)
