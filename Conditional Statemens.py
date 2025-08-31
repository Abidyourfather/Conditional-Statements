number = float(input("Enter a number"))
if number > 0:
  print("The number is a positive")
elif number < 0:
  print("The number is negetive")
else:
  print("The number is zero (neutral)")


marks = float(input("Enter the marks from your exam: "))
if marks >= 90:
    grade = 'A+'
elif marks >= 80:
    grade = 'A'
elif marks >=70:
    grade = 'B'
elif marks >=60:
    grade = 'C'
else:
   grade = 'F'
print(f"Your grade is {grade}")

#Traditional way of even and odd finding
num = float(input("Enter a number:"))
if (num%2 == 1):
  print(f"{num} is a Odd Number")
else:
     print(f"{num} is a Even Number")

#Ternary Operator
#Pythonic Modern One liner Code
even_odd = f"{num} is an Odd Number" if num%2==1 else f"{num} is a even number"
print(even_odd)