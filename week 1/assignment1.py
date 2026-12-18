# Temperature Converter:
# Convert Celsius ↔ Fahrenheit using functions
def celsius_to_fahrenheit(celsius):
    return (celsius*9/5)+32
def fahrenheit_to_celsius(fahrenheit):
    return (fahrenheit-32)*5/9
celsius=float(input("Enter temperature in Celsius: "))
fahrenheit=float(input("Enter temperature in Fahrenheit: "))

print("Temperature in Fahrenheit:", celsius_to_fahrenheit(celsius))
print("Temperature in Celsius:", fahrenheit_to_celsius(fahrenheit))



# Student Grade Calculator:
# Take marks as input, calculate average & assign grades

marks=int(input("Enter marks (0-100): "))
if marks >= 90:
    grade = 'A'
elif marks >= 80:
    grade = 'B'
elif marks >= 70:
    grade = 'C'
elif marks >= 60:
    grade = 'D'
else:
    grade = 'F'
avg = marks  # Assuming marks is the average for simplicity
print("Grade:", grade)
print("Average:", avg)



# Even/Odd & Prime Number Checker
num = int(input("Enter a number: "))
if num % 2 == 0:
    print("Even number")
else:
    print("Odd number")
prime = True
if num > 1:
    for i in range(2, int(num**0.5) + 1):
        if num % i == 0:
            prime = False
            break
    if prime:
        print("Prime number")
    else:
        print("Not a prime number")