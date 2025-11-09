import math

# Take input from user
num = int(input("Enter a number: "))

# Calculate square root
sqrt_val = math.sqrt(num)
print(f"Square root of {num} = {sqrt_val}")

# Calculate factorial
fact_val = math.factorial(num)
print(f"Factorial of {num} = {fact_val}")

# Calculate power
base = int(input("\nEnter base number: "))
exp = int(input("Enter exponent: "))
power_val = math.pow(base, exp)
print(f"{base} raised to the power {exp} = {power_val}")
