import numpy as np

# 1. Array Creation
# Create a 1-dimensional array from a Python list
arr1d = np.array([10, 20, 30, 40, 50])
# Create a 2-dimensional array
arr2d = np.array([[1, 2, 3], [4, 5, 6]])
# Create an array with a specified range of values
arr_range = np.arange(5) # [0, 1, 2, 3, 4]
# Create an array of zeros
arr_zeros = np.zeros((2, 2))
# Create an array of ones
arr_ones = np.ones((1, 3))

print(f"1D Array: {arr1d}")
print(f"2D Array:\n{arr2d}")
print("-" * 20)

a = np.array([10, 20, 30, 40])
b = np.array([1, 2, 3, 4])

# Addition (element-wise)
c_add = a + b 
# or use np.add(a, b)
print(f"Addition: {c_add}") # Output: [11 22 33 44]

# Subtraction (element-wise)
c_sub = a - b
# or use np.subtract(a, b)
print(f"Subtraction: {c_sub}") # Output: [ 9 18 27 36]

# Multiplication (element-wise)
c_mul = a * b
# or use np.multiply(a, b)
print(f"Multiplication: {c_mul}") # Output: [ 10  40  90 160]

# Division (element-wise)
c_div = a / b
# or use np.divide(a, b)
print(f"Division: {c_div}") # Output: [10. 10. 10. 10.]

# Exponentiation (element-wise)
c_pow = a ** 2
# or use np.power(a, 2)
print(f"Power: {c_pow}") # Output: [ 100  400  900 1600]

# Operations with a scalar value
c_scalar = a * 2
print(f"Scalar Multiplication: {c_scalar}") # Output: [20 40 60 80]

# Matrix multiplication (use the @ operator or .dot() method)
A = np.array([[1, 1], [0, 1]])
B = np.array([[2, 0], [3, 4]])
C_matrix_prod = A @ B 
# or use A.dot(B)
print(f"Matrix Product:\n{C_matrix_prod}")
print("-" * 20)

arr_stats = np.array([[1, 2, 3], [4, 5, 6]])

# Sum of all elements
total_sum = np.sum(arr_stats)
# or use arr_stats.sum()
print(f"Total Sum: {total_sum}") # Output: 21

# Minimum and Maximum values
min_val = arr_stats.min()
max_val = arr_stats.max()
print(f"Minimum Value: {min_val}, Maximum Value: {max_val}")

# Mean (average) and Standard Deviation
mean_val = arr_stats.mean()
std_dev = arr_stats.std()
print(f"Mean: {mean_val}, Standard Deviation: {std_dev}")

# Operations along a specific axis (e.g., sum of columns or rows)
# axis=0 refers to columns, axis=1 refers to rows
sum_columns = arr_stats.sum(axis=0)
sum_rows = arr_stats.sum(axis=1)
print(f"Sum of columns: {sum_columns}") # Output: [5 7 9]
print(f"Sum of rows: {sum_rows}") # Output: [ 6 15]
print("-" * 20)

arr_manip = np.arange(12) # [0, 1, 2, ..., 11]

# Reshaping the array
# Convert 1D array to a 3x4 2D array
arr_reshaped = arr_manip.reshape(3, 4) 
print(f"Reshaped 3x4 array:\n{arr_reshaped}")

# Flattening the array (back to 1D)
arr_flattened = arr_reshaped.ravel()
print(f"Flattened array: {arr_flattened}")

# Transposing the array (swapping rows and columns)
arr_transposed = arr_reshaped.T
print(f"Transposed array:\n{arr_transposed}")

# Sorting the array
arr_unsorted = np.array([3, 1, 2, 5, 4])
arr_sorted = np.sort(arr_unsorted)
print(f"Sorted array: {arr_sorted}")
print("-" * 20)

arr_slice = np.arange(10) # [0, 1, 2, ..., 9]

# Access a single element (0-indexed)
print(f"First element: {arr_slice[0]}") # Output: 0

# Slice a portion of the array (elements from index 2 to 5, exclusive of 6)
print(f"Slice from index 2 to 5: {arr_slice[2:6]}") # Output: [2, 3, 4, 5]

# Slicing with a step (every second element)
print(f"Every second element: {arr_slice[::2]}") # Output: [0, 2, 4, 6, 8]

# Reverse an array using slicing
print(f"Reversed array: {arr_slice[::-1]}") # Output: [9, 8, ..., 0]

# Conditional indexing (boolean masking)
# Get elements greater than 5
arr_filtered = arr_slice[arr_slice > 5] 
print(f"Elements greater than 5: {arr_filtered}") # Output: [6, 7, 8, 9]
print("-" * 20)

