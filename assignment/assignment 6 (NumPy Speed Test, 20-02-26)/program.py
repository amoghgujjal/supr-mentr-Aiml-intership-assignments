import time
import numpy as np

size = 1_000_000

# Python Lists
list1 = list(range(size))
list2 = list(range(size))

# NumPy Arrays
array1 = np.arange(size)
array2 = np.arange(size)

# ---------------------------
# List Operations
# ---------------------------
start = time.time()

# Element-wise addition (using loop)
result_list = [list1[i] + list2[i] for i in range(size)]
total_list = sum(result_list)

end = time.time()
list_time = end - start

# ---------------------------
# NumPy Operations
# ---------------------------
start = time.time()

# Vectorized addition
result_array = array1 + array2
total_array = np.sum(result_array)

end = time.time()
numpy_time = end - start

# ---------------------------
# Output
# ---------------------------
print("Execution Time Comparison:")
print(f"Python List Time : {list_time:.6f} seconds")
print(f"NumPy Array Time : {numpy_time:.6f} seconds")

print("\nSum Results:")
print(f"List Sum  : {total_list}")
print(f"NumPy Sum : {total_array}")