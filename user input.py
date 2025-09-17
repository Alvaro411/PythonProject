# Temperature Converter Program
# Your Name: Alvaro Boutin 
# Date: 08/28/25

# Print a welcome message
print("=== Temperature Converter ===")
print("Convert Celsius to Fahrenheit")
print()

# TODO: Get temperature in Celsius from user
# Hint: Use input() with a prompt
C_str = input("Enter Celsius to Celsius: ")


# TODO: Convert the input string to a number
# Hint: Should you use int() or float()?
c = float(C_str)

# TODO: Calculate Fahrenheit
f = c * 9 / 5 + 32




# TODO: Display the result
# Show both the Celsius and Fahrenheit values
print(f"{c}°C is equal to {f}°F")

print()
print("Thank you for using the Temperature Converter!")
