


def generate_temps():
    temp_celsius = float(input("Enter temperature in Celsius: "))
    temp_fahrenheit = (temp_celsius * 9/5) + 32
    return temp_celsius,temp_fahrenheit


def print_temperature(temp_celsius, temp_fahrenheit):
    print(f"{temp_celsius} degrees Celsius is equal to {temp_fahrenheit} degrees Fahrenheit.")


def convert_temp():
    temp_celsius, temp_fahrenheit = generate_temps()
    print_temperature(temp_celsius, temp_fahrenheit)

convert_temp()
