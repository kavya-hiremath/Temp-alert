# temperature_alert.py

try:
    temp = float(input("Enter temperature in °C: "))

    if temp < 15:
        print("Cold")
    elif 15 <= temp <= 30:
        print("Normal")
    else:
        print("Hot")

except ValueError:
    print("Please enter a valid number.")
