import requests

api_key = "58dffa20331b5a688361ef89f5ddb37a"
which_city = input("Choose city: ")

data_link = requests.get(
    f"https://api.openweathermap.org/data/2.5/weather?q={which_city}&units=imperial&APPID={api_key}")

if data_link.json()["cod"] == "404":
    print("This city does not exist in this world, yet")
else:
    weather = data_link.json()["weather"][0]["main"]
    temp = round(data_link.json()["main"]["temp"])

    print(f"In {which_city} today is {weather}")
    print(f"and temperature is {(temp-32)*(5/9)} Celcius")
