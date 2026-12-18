# Write a program to calculate area of a circle
radius=(float(input("enter the radius of circle:")))
area=3.14*radius*radius
print(area)


#  Check whether a number is even or odd.
num=int(input("enter a number:"))
if num%2==0:
    print("even number")
else:
    print("odd number")


# Find factorial using recursion
factorial=int(input("enter a number:"))
def fact(n):
    if n == 0:
        return 1
    else:
        return n * fact(n-1)
print(fact(factorial))


# Count vowels and consonants in a string.
string=input("enter a string:")
vowels=0
consonants=0
for char in string:
    if char.isalpha():
        if char.lower() in 'aeiou':
            vowels+=1
        else:
            consonants+=1
print("Number of vowels:",vowels)
print("Number of consonants:",consonants)



# Print Fibonacci sequence up to n terms
n=int(input("enter the number of terms:"))
a, b = 0, 1
for _ in range(n):
    print(a, end=' ')
    a, b = b, a + b