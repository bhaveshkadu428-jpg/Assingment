import numpy as np

# que no 1 
arr = np.array([2.5,3.5,6.5,4.5,1.5])
print(arr)

# que no 2
arr = np.array([1.1,2.2,3.3,4.4,5.5],dtype=np.float32)
print(arr)

# que no 3
arr = np.array([2.7,5.9,3.4,2.2,4.9],dtype=np.float64)
print(arr)

# que no 4
arr = np.array([1.11,2.22,3.33,4.44,5.55],dtype=np.float32)
arr2 = np.array([1.11,2.22,3.33,4.44,5.55],dtype=np.float64)
print(arr)
print(arr2)

# que no 5
arr = np.array([9.1,7.6,3.8,1.5,7.3])
print(arr.dtype)


# que no 6
arr = np.array([1.1223783789,3.687186485,5.173198857])
arr1 = arr.astype(np.float32)
arr2 = arr.astype(np.float64)

print("Difference:", arr1 - arr2)
print("Equal:", np.all(arr1 == arr2))

# que no 7
arr = np.array([1.5,2.3,66.55,3.5489],dtype=np.float32)
print(arr.dtype)
print(arr.itemsize)

# que no 8
arr = np.array([1.235,56.35,8.8143],dtype=np.float64)
print(arr.dtype)
print(arr.itemsize)

# que no 9
arr = np.array([1.2,3.5,6.4,8.7])
arr_1 = arr.astype(np.float32)
arr_2 = arr.astype(np.float64)
print("float32 bytes:", arr_1.nbytes)
print("float64 bytes:", arr_2.nbytes)

# que no 10
arr = np.array([1.1223783789, 3.687186485, 5.173198857])
arr1 = arr.astype(np.float32)
arr2 = arr.astype(np.float64)

print("Difference:", arr1 - arr2)
print("Equal:", np.all(arr1 == arr2))
print("Memory float32:", arr1.nbytes)
print("Memory float64:", arr2.nbytes)