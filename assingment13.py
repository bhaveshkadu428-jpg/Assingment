import numpy as np

# que no 1
arr1 = np.array([1.2,3.3,4.5,6.9,8.7],dtype=np.float32)
print(arr1)

# que no 2
arr2 = np.array([1.2,3.3,4.5,6.9,8.7],dtype=np.float64)
print(arr2)

# que no 3
print(arr1.dtype)
print(arr2.dtype)

# que no 4
print(arr1.itemsize)
print(arr2.itemsize)

# que no 5
arr3 = np.array([11.1,22.2,33.3,44.4,55.5,66.6,77.7,88.8,99.9,10.01],dtype=np.float32)
print(arr3.nbytes)

# que no 6
arr4 = np.array([11.1,22.2,33.3,44.4,55.5,66.6,77.7,88.8,99.9,10.01],dtype=np.float64)
print(arr4.nbytes)


# que no 7
arr32 = np.ones(100,dtype=np.float32)
arr64 = np.ones(100,dtype=np.float64)

print("Memory difference: ",arr64.nbytes-arr32.nbytes)
print("float64 takes :", arr64.nbytes/arr32.nbytes ,"times")

# que no 8
arr5 = np.array([1.2,2,3.3,4.5,6.9],dtype=np.float32)
print(arr5.dtype)
a = arr5.astype(np.float64)
print(a.dtype)

# que no 9
arr6 = np.array([1.1,2.23,3.364,5.9653,5.68147],dtype=np.float64)
print(arr6.dtype)
arr7 = arr6.astype(np.float32)
print(arr7.dtype)

# que no 10

values = np.array([1.2,2.5,3.745,4.3148,5.69875,6.32187])
arr32 = values.astype(np.float32)
arr64 = values.astype(np.float64)
print("itemsize :",arr64.itemsize-arr32.itemsize)
print("nbytes :",arr64.nbytes/arr32.nbytes,"Times")
print("precision :",arr64-arr32)
