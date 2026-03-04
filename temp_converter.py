
# rewrite to use functions 


def generate_temps():
    temp_celsius = float(input("Enter temperature in Celsius: "))
    temp_fahrenheit = (temp_celsius * 9/5) + 32
    return temp_celsius,temp_fahrenheit

temp_celsius, temp_fahrenheit = generate_temps()


def print_temperature(temp_celsius, temp_fahrenheit):
    print(f"{temp_celsius} degrees Celsius is equal to {temp_fahrenheit} degrees Fahrenheit.")

print_temperature(temp_celsius, temp_fahrenheit)
