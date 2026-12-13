import numpy as np

arr = np.array([10, 20, 30, 40, 50])

print(arr)






arr = np.array([10, 20, 30, 40, 50])

print(arr[0])
print(arr[2])
print(arr[-1])



# Program 1: Perform different operations on an array

import numpy as np

arr = np.array([10, 20, 30, 40, 50])

print("Original Array:", arr)
print("Addition:", arr + 5)
print("Subtraction:", arr - 5)
print("Multiplication:", arr * 2)
print("Division:", arr / 2)
print("Square:", arr ** 2)

print("Maximum:", np.max(arr))
print("Minimum:", np.min(arr))
print("Sum:", np.sum(arr))
print("Mean:", np.mean(arr))
print("Median:", np.median(arr))
print("Standard Deviation:", np.std(arr))








# Program 2: Matrix operations using NumPy

import numpy as np

a = np.array([[1, 2], [3, 4]])
b = np.array([[5, 6], [7, 8]])

print("Matrix A:")
print(a)

print("Matrix B:")
print(b)

print("Addition:")
print(a + b)

print("Subtraction:")
print(a - b)

print("Multiplication:")
print(a * b)

print("Matrix Multiplication:")
print(np.dot(a, b))

print("Transpose of A:")
print(np.transpose(a))

print("Determinant of A:")
print(np.linalg.det(a))

print("Inverse of A:")
print(np.linalg.inv(a))