
# DAY 4 - Conditional and Loop Exercises

# Exercise 1: Even or Odd
n = 10

if n % 2 == 0:
    print("Even Number")
else:
    print("Odd Number")


# Exercise 2: Positive or Negative
n = -5

if n > 0:
    print("Positive")
elif n < 0:
    print("Negative")
else:
    print("Zero")


# Exercise 3: Find the Largest of Three Numbers
a = 10
b = 20
c = 15

if a >= b and a >= c:
    print("Largest:", a)
elif b >= a and b >= c:
    print("Largest:", b)
else:
    print("Largest:", c)


# Exercise 4: Multiplication Table
n = 5

for i in range(1, 11):
    print(n, "x", i, "=", n * i)


# Exercise 5: Sum of First 10 Numbers
total = 0

for i in range(1, 11):
    total = total + i

print("Sum:", total)
