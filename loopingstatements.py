# conditional_statements_assignment.py

# 1. Check whether a number is positive, negative, or zero
num = int(input("1. Enter a number: "))
if num > 0:
    print("Positive")
elif num < 0:
    print("Negative")
else:
    print("Zero")

# 2. Check if a number is even or odd
num = int(input("\n2. Enter a number: "))
if num % 2 == 0:
    print("Even")
else:
    print("Odd")

# 3. Check voting eligibility
age = int(input("\n3. Enter your age: "))
if age >= 18:
    print("Eligible to vote")
else:
    print("Not eligible to vote")

# 4. Print the greater of two numbers
num1 = int(input("\n4. Enter first number: "))
num2 = int(input("Enter second number: "))
if num1 > num2:
    print("Greater number is:", num1)
elif num2 > num1:
    print("Greater number is:", num2)
else:
    print("Both numbers are equal")

# 5. Check divisibility by 5
num = int(input("\n5. Enter a number: "))
if num % 5 == 0:
    print("Divisible by 5")
else:
    print("Not divisible by 5")

# 6. Check if multiple of 3
num = int(input("\n6. Enter a number: "))
if num % 3 == 0:
    print("Multiple of 3")
else:
    print("Not multiple of 3")

# 7. Check vowel or consonant
ch = input("\n7. Enter a character: ").lower()

if len(ch) == 1 and ch.isalpha():
    if ch in "aeiou":
        print("Vowel")
    else:
        print("Consonant")
else:
    print("Invalid input")

# 8. Check if number is greater than 100
num = int(input("\n8. Enter a number: "))
if num > 100:
    print("Greater than 100")
else:
    print("Not greater than 100")

# 9. Check leap year
year = int(input("\n9. Enter a year: "))
if (year % 400 == 0) or (year % 4 == 0 and year % 100 != 0):
    print("Leap Year")
else:
    print("Not a Leap Year")

# 10. Check temperature
temp = float(input("\n10. Enter temperature: "))
if temp > 30:
    print("Hot")
else:
    print("Cold")

# 11. Print grade based on marks
marks = float(input("\n11. Enter marks: "))
if marks >= 90:
    print("Grade A")
elif marks >= 75:
    print("Grade B")
elif marks >= 50:
    print("Grade C")
else:
    print("Fail")

# 12. Simple Calculator
num1 = float(input("\n12. Enter first number: "))
operator = input("Enter operator (+, -, *, /): ")
num2 = float(input("Enter second number: "))

if operator == "+":
    print("Result =", num1 + num2)
elif operator == "-":
    print("Result =", num1 - num2)
elif operator == "*":
    print("Result =", num1 * num2)
elif operator == "/":
    if num2 != 0:
        print("Result =", num1 / num2)
    else:
        print("Cannot divide by zero")
else:
    print("Invalid operator")