
# rewrite to use functions 


temp_celsius = float(input("Enter temperature in Celsius: "))
temp_fahrenheit = (temp_celsius * 9/5) + 32


def print_temperature(temp_celsius, temp_fahrenheit):
    print(f"{temp_celsius} degrees Celsius is equal to {temp_fahrenheit} degrees Fahrenheit.")

print_temperature(temp_celsius, temp_fahrenheit)
