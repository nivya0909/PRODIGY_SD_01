user_input = input("Enter temperature : ")
user_input = user_input.strip().lower()

value = ""
unit = ""

for char in user_input:
    if char.isdigit() or char == ".":
        value += char
    elif char.isalpha():
        unit += char

value = float(value)

if unit in ["c", "celsius"]:
    f = (value * 9/5) + 32
    k = value + 273.15
    print(f"Fahrenheit: {f:.2f} °F")
    print(f"Kelvin: {k:.2f} K")

elif unit in ["f", "fahrenheit"]:
    c = (value - 32) * 5/9
    k = c + 273.15
    print(f"Celsius: {c:.2f} °C")
    print(f"Kelvin: {k:.2f} K")

elif unit in ["k", "kelvin"]:
    c = value - 273.15
    f = (c * 9/5) + 32
    print(f"Celsius: {c:.2f} °C")
    print(f"Fahrenheit: {f:.2f} °F")

else:
    print("Invalid unit")

    
