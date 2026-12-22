#vector
import numpy as np

'''
house = np.array([1200,3,2])

print("Vectors")

print("vector house:", house )
print("number of elements:", len(house)) #number of rows
print("shape of house:", house.shape) #rows and columns
print("house size:", house[0]) #first element
print("bedrooms:", house[1]) #second element
print("bathrooms:", house[2]) #third element

print("Vector operations")

#Vector operations
a=np.array([1,2])
b=np.array([3,4])

print("addition:", a + b)
print("subtraction:", a - b)
print("multiplication:", np.dot(a, b))
'''


#Matrices
matrix_a = np.array([
    [1, 2],
    [3, 4]
])  

matrix_b = np.array([
    [5, 6],
    [7, 8]
])

print ("Matrix operations")

print("Matrix A:\n", matrix_a)
print("Matrix B:\n", matrix_b)

print("Addition:\n", matrix_a + matrix_b)
print("Subtraction:\n", matrix_a - matrix_b)
print("Multiplication:\n", np.dot(matrix_a,matrix_b)) #np.matmul(A, B) = np.dot(A,B)
#and result = A @ B uses the @ operator in Python to perform matrix multiplication

print("Transpose of Matrix A:\n", matrix_a.T) #converts the rows of a matrix into columns and the columns into rows
print("Matrix Shape:", matrix_a.shape)





















