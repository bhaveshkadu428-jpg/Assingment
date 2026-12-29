import numpy as np


# que no 1
arr = np.array([1,2,3,4.9,5])
print(arr,arr.dtype)

# que no 2
arr = np.array([10, 20, 30.5, 40])
print(arr,arr.dtype)

# que no 3
arr = np.array([1, 2, 3.75, 4])
print(arr.dtype)

# que no 4
arr = np.array([100, 200, 5.5])
print(arr.dtype)

# que no 5
arr = np.array([10.0, 20, 30, 40.5])
print(arr)
print(arr.dtype)

# que no 6
arr = np.array([1, 2.5, 3, 4.5])
print(arr.dtype)

# que no 7
arr = np.array([1,2,3,4,5])
arr1 = np.array([1.1,2.2,3.3,4.4,5.5])
print(arr.dtype)
print(arr1.dtype)

# que no 8
arr = np.array([1,2,3,4.5,6.5])     # NumPy arrays store only one data type at a time, 
print(arr)                          # so if there is any decimal value, the whole array becomes 
print(arr.dtype)                    # float64 to keep the decimal part instead of cutting it off.

# que no 9
arr = np.array([5,10,15.25,20])
print(arr)
print(arr.dtype)            # 5, 10, 20 are shown as 5., 10., 20. (float64)

# que no 10
arr1 = np.array([1,2,3,4.6,5.5])
arr2 = np.array([2.5,6.3,4.5,33,7])
arr3 = np.array([10,20,30,5.9,6.9])

print(arr1)
print(arr2)
print(arr3)

print(arr1.dtype)
print(arr2.dtype)
print(arr3.dtype)
print("All three have same dtype:", arr1.dtype == arr2.dtype == arr3.dtype)