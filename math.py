

a = float(input("Enter first number :"))
b = float(input("Enter seconds number :"))

addition = a + b
subtraction = a - b
multiplication = a * b 
if b != 0:
 division = a / b 
else:
 division = " Invalid syntex "

print(f"Addition : {a} + {b} =", addition)
print(f"Subtraction : {a} - {b} =", subtraction)
print(f"Multiplication: {a} * {b} =", multiplication)
print(f"Division: {a} / {b} =", division)