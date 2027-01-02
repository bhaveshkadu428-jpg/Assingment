import numpy as np

# que no 1
arr1 = np.array([1,2,3,4,6,7],dtype=np.int8)
print(arr1)

# que no 2
arr2 = np.array([2.2,2,3,4,5],dtype=np.int16)
print(arr2)

# que no 3
arr3 = np.array([4,5,6,7,6.9,3.3],dtype=np.int32)
print(arr3)

# que no 4
arr4 = np.array([2.8,9.36,6,5,7],dtype=np.int64)
print(arr4)

# que no 5
print(arr1)
print(arr2)
print(arr3)
print(arr4)

# que no 6
arr5 = np.array([-128,120,0,120,127],dtype=np.int8)
print(arr5)
print(arr5.dtype)

# que no 7
arr6 = np.array([1,2,53,87,93],dtype=np.uint8)
print(arr6)

# que no 8
arr7 = np.array([1,2,3,4,5,8],dtype=np.uint8)
print(arr7)
print(arr7.dtype)
print(arr7.itemsize)

# que no 9
arr8 = np.array([1,2,3,4,5],dtype=np.int8)
arr9 = np.array([5,15,20,25,30],dtype=np.int16)
print(arr9.nbytes/arr8.nbytes,"Times bytes than int8")

# que no 10
a1 = np.array([10,20,30,40,50],dtype=np.int8)
a2 = np.array([10,20,30,40,50],dtype=np.int16)
a3 = np.array([10,20,30,40,50],dtype=np.int32)
a4 = np.array([10,20,30,40,50],dtype=np.int64)

print("int8  :", a1.itemsize, "byte")
print("int16 :", a2.itemsize, "bytes")
print("int32 :", a3.itemsize, "bytes")
print("int64 :", a4.itemsize, "bytes")

print(a1.nbytes,"bytes total | range -128 to 127")
print(a2.nbytes,"bytes total | range -32768 to 32767")
print(a3.nbytes,"bytes total | range -2147483648 to 2147483647")
print(a4.nbytes,"bytes total | range -9223372036854775808 to 9223372036854775807")