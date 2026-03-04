"""
    Name: Temperature Converter Refactor Participation Activity
    Description: A refactored version of a monolithic structure for a temp
    converter
    Author: Jordan Betz
    Date: 3/4/2026    
"""


def generate_temp_fahrenheit(temp_celsius: float):
    """Calculates the temperature from celcius to fahrenheit

    Args:
        temp_celsius (float): Input celsius temperature

    Returns:
        Float: Calculated fahrenheit value
    """
    
    temp_fahrenheit: float = (temp_celsius * 9/5) + 32
    return temp_fahrenheit


def print_temperature(temp_celsius: float, temp_fahrenheit: float):
    """Prints the final result text about the temp in celsius and fahrenheit

    Args:
        temp_celsius (float): Input celsius temperature
        temp_fahrenheit (float): Calculated fahrenheit value
    """
    
    print(f"{temp_celsius} degrees Celsius is equal to {temp_fahrenheit}", 
          " degrees Fahrenheit.")


def convert_temp():
    """Orchestrates the functions of the model to convert the temperature from
    Celsious to Fahrenheit
    """
    
    temp_celsius: float = float(input("Enter temperature in Celsius: "))
    temp_fahrenheit: float = generate_temp_fahrenheit(temp_celsius)
    print_temperature(temp_celsius, temp_fahrenheit)


if __name__ == "__main__":
    convert_temp()
