temp = float(input("Enter temperature in Celsius: "))

if temp < 20:
    print("Cold Temperature")
elif temp <= 35:
    print("Normal Temperature")
else:
    print("High Temperature")
temp = float(input("Enter body temperature (°C): "))

if temp < 36:
    print("Below Normal")
elif 36 <= temp <= 37.5:
    print("Normal Body Temperature")
else:
    print("Fever Detected")
