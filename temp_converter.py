


def generate_temp_fahrenheit(temp_celsius: float):
    temp_fahrenheit: float = (temp_celsius * 9/5) + 32
    return temp_fahrenheit


def print_temperature(temp_celsius: float, temp_fahrenheit: float):
    print(f"{temp_celsius} degrees Celsius is equal to {temp_fahrenheit} degrees Fahrenheit.")


def convert_temp():
    temp_celsius: float = float(input("Enter temperature in Celsius: "))
    temp_fahrenheit: float = generate_temp_fahrenheit(temp_celsius)
    print_temperature(temp_celsius, temp_fahrenheit)

if __name__ == "__main__":
    convert_temp()
