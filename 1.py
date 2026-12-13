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