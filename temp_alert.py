# temp_alert.py
import sys

if len(sys.argv) < 2:
    print("Usage: python temp_alert.py <temperature_in_C>")
    sys.exit(1)

try:
    temp = float(sys.argv[1])

    if temp < 15:
        print("Cold")
    elif 15 <= temp <= 30:
        print("Normal")
    else:
        print("Hot")

except ValueError:
    print("Please provide a valid number for temperature.")
