def weather_conditions(temperature):
    if temperature == "summer":
        return "It is very hot"
    elif temperature == "winter":
         return "It is very cold"
    elif temperature == "spring" or  temperature == "autumn":
        return "PERFECT WEATHER!!!!"
    else:
        return "ERROR"

