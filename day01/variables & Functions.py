# Day 1 - Mathematics for AI/ML
# Variables
y=5
x=2

print ("Addition:", x + y)
print ("Subtraction:", x - y)
print ("Multiplication:", x * y)
print ("Division:", x / y)

# Mathematical function
def predict(x):
    return 2 * x + 3

#Test different inputs

for value in range(1, 6):
    result = predict(value)
    print(f"input: {value}, predict output: {result}")