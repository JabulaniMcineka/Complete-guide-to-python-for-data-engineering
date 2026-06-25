# ==========================================
# Python Fundamentals for Data Engineering
# ==========================================

# ==========================================
# 1. Tupples
# ==========================================
employee = (1, 'Deepack', 'Indore', 9832333)
print(employee)
print(employee[1])
print(len(employee))
print(employee[1])

# # ==========================================
# # 2. Arithmetic Operators
# # ==========================================

# num1 = 10
# num2 = 5

# print("Addition:", num1 + num2)
# print("Subtraction:", num1 - num2)
# print("Multiplication:", num1 * num2)
# print("Division:", num1 / num2)
# print("Floor Division:", num1 // num2)
# print("Modulus:", num1 % num2)
# print("Exponent:", num1 ** num2)

# # ==========================================
# # 3. Comparison Operators
# # ==========================================

# print("Equal:", num1 == num2)
# print("Not Equal:", num1 != num2)
# print("Greater Than:", num1 > num2)
# print("Less Than:", num1 < num2)
# print("Greater or Equal:", num1 >= num2)
# print("Less or Equal:", num1 <= num2)

# # ==========================================
# # 4. Control Structures
# # ==========================================

# # If-Else
# if age >= 18:
#     print("You are an adult.")
# else:
#     print("You are a minor.")

# # For Loop
# print("\nFor Loop")
# for i in range(5):
#     print(f"Iteration {i}")

# # While Loop
# print("\nWhile Loop")
# current_age = age

# while current_age < 35:
#     print(current_age)
#     current_age += 1

# # ==========================================
# # 5. Functions
# # ==========================================

# def greet(person):
#     print(f"Hello, {person}!")

# greet("Alice")


# def add_numbers(a, b):
#     return a + b

# result = add_numbers(10, 5)
# print("Sum:", result)

# # ==========================================
# # 6. Modules and Libraries
# # ==========================================

# import math

# print("Square Root:", math.sqrt(16))
# print("Pi:", math.pi)

# # Pandas Example
# # import pandas as pd
# #
# # data = {
# #     "Name": ["John", "Anna"],
# #     "Age": [28, 25]
# # }
# #
# # df = pd.DataFrame(data)
# # print(df)

# # ==========================================
# # 7. String Manipulation
# # ==========================================

# text = " Hello Data Engineering!! "

# print(text)
# print(text.strip())
# print(text.lower())
# print(text.upper())
# print(text.replace("Engineering", "Science"))
# print(text.split())

# # ==========================================
# # 8. Error Handling
# # ==========================================

# try:
#     number = 10 / 0
# except ZeroDivisionError:
#     print("You cannot divide by zero.")

# # ==========================================
# # 9. Code Challenge
# # Reverse a String
# # ==========================================

# def reverse_string(text):
#     result = ""

#     for i in range(len(text) - 1, -1, -1):
#         result += text[i]

#     return result

# print(reverse_string("Python"))