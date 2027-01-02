import numpy as np

# que no 1
a1 = np.array([1.2,2.3,5.6,7.9,8.4])
b1 = a1.astype(np.int32)

# que no 2
print(a1)
print(b1)

# que no 3
print(a1.dtype)
print(b1.dtype)

# que no 4
a2 = np.array([1,2,3,4,5],dtype=np.int32)
b2 = a2.astype(np.float64)

# que no 5
a3 = np.array([1,5,6,7,9,3],dtype=np.float64)
b3 = a3.astype(np.float32)
print(a3)
print(b3)

# que no 6
a4 = np.array([1,2,3,4,5])
b4 = a4.astype(np.float32)

# que no 7
a5 = np.array([1,2,3,4,5],dtype=np.int64)
b5 = a5.astype(np.int8)

# que no 8
a6 = np.array([1.2,5.6,47.8,9.8,6.4,3.2])
b6 = a6.astype(np.int64)
print("data loss :",a6-b6)

# que no 9
a7 = np.array([1,2,3,4,5],dtype=np.int8)
a8 = np.array([1,2,3,4,5,6,7],dtype=np.int32)
b7 = a8.astype(np.int8)

print(b7)
print(b7.dtype)

# que no 10
a9 = np.array([1,2,3.9,4,5.9,6.2562])
b8 = a9.astype(np.int64)
print(a9-b8)

a10 = np.array([100,120,130,200],dtype=np.int16)
b9 = a10.astype(np.int8)
print("before :",a10)
print("After :",b9)
