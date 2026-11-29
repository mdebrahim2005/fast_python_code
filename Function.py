def sum(a, b):
    print(a + b)


sum(10,20)

# Convert Fahrenheit to Celsius

def fahrenheit_to_celsius(fahrenheit):
  return (fahrenheit - 32) * 5 / 9

print(fahrenheit_to_celsius(32))  # Output: 0
print(fahrenheit_to_celsius(212))  # Output: 100

# lamda function

c = lambda a, b : a + b
print(c(55,39))