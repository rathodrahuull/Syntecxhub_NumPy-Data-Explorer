
import numpy as np
import time

print("===== NumPy Data Explorer =====")

# Array Creation
arr1 = np.array([10, 20, 30, 40, 50])
arr2 = np.arange(1, 11)
arr3 = np.random.randint(1, 100, size=(3, 3))

print("\nArray 1:", arr1)
print("Array 2:", arr2)
print("Array 3:\n", arr3)

# Indexing & Slicing
print("\nIndexing:", arr1[0])
print("Slicing:", arr1[1:4])

# Mathematical Operations
print("\nAdd:", arr1 + 5)
print("Multiply:", arr1 * 2)

# Statistical Operations
print("\nMean:", np.mean(arr3))
print("Max:", np.max(arr3))

# Reshaping
reshaped = arr2.reshape(2, 5)
print("\nReshaped:\n", reshaped)

# Broadcasting
print("\nBroadcasting:\n", arr3 + 10)

# Save & Load
np.save("data.npy", arr3)
loaded = np.load("data.npy")
print("\nLoaded:\n", loaded)

# Performance
start = time.time()
l = list(range(1000000))
[x*2 for x in l]
print("\nList Time:", time.time()-start)

start = time.time()
n = np.arange(1000000)
n*2
print("NumPy Time:", time.time()-start)

print("\nProject Completed")
