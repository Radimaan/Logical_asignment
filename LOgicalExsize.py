# 1
print("Question 1:")
x = 5
y = "5"
print(x + int(y) * 2)   # 15

# 2
print("Question 2:")
x = 10
y = x
x = x + 5
y = y * 2
print(x, y)   # 15 20

# 3
print("Question 3:")
data = ["Python", 3, 8.5]
a, b, c = data
print(a * b)   # PythonPythonPython

# 4 (Fix)
print("Question 4:")
x = 10
y = "20"
print(x + int(y))      # 30
print(str(x) + y)      # 1020

# 5 (Fix)
print("Question 5:")
x = "Hello"
def change():
    global x
    x = "World"
change()
print(x)   # World

# 6
print("Question 6:")
print("Age:", 20 + 5, "Years" + " Old")   # Age: 25 Years Old

# 7
print("Question 7:")

x = y = z = 10
x += 5
y *= 2
z -= 3
print(x, y, z)   # 15 20 7

# 8
print("Question 8:")
age = 25
Age = 30
print(age + Age)   # 55

# 9 (Fix)
print("Question 9:")
fruits = ["apple", "banana", "mango"]
x, y, z = fruits
print(x, y, z)

# 10
print("Question 10:")
x = "3"
y = 2
z = float(x) * y + int(x)
print(z)   # 9.0

# 11
print("Question 11:")
print("Hello", end="-")
print("World", end="-")
print("Python")   # Hello-World-Python

# 12
print("Question 12:")
x = "10"
y = "5"
print(int(x) + int(y) * int(x))   # 60

# 13
print("Question 13:")
x = 5
x = x + 2
x = x * x
x = x - 3
print(x)   # 46

# 14
print("Question 14:")
my_var = 10
myVar = 20
print(my_var + myVar)   # 30

# 15
print("Question 15:")
x, y = 5, 10
x, y = y, x + y
print(x, y)   # 10 15