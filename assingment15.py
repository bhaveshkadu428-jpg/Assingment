import numpy as np

# que no 1
a1 = np.array([10,50,110,114,126],dtype=np.int8)
print(a1)

# que no 2
a2 = np.array([-127,50,110,114,126],dtype=np.int8)
print(a2)

# que no 3
a3 =  np.array([1127,1150,1110,1114,1261],dtype=np.int16)
print(a3)

# que no 4
print(a1.dtype)
print(a1.itemsize)

import numpy as np

# que no 5
a5 = np.array([125, 126, 127], dtype=np.int8)
print(a5)
print(a5 + 1)

# que no 6
a6 = np.array([125, 126, 127], dtype=np.int16)
print(a6)
print(a6 + 1)

# que no 7 
print("int8  range : -128 to 127")
print("int16 range : -32768 to 32767")

# que no 8 
a8_small = np.array([125, 126, 127], dtype=np.int8)
a8_large = np.array([125, 126, 127], dtype=np.int16)

print("int8  (127 + 5) :", a8_small + 5)
print("int16 (127 + 5) :", a8_large + 5)

# que no 9 
a9 = np.array([500, 1000, 2000], dtype=np.int32)
print(a9)
print(a9 + 500)

# que no 10 
b1 = np.array([10, 20, 30], dtype=np.int8)
b2 = np.array([10, 20, 30], dtype=np.int16)
b3 = np.array([10, 20, 30], dtype=np.int32)

print("int8  | bits:", b1.itemsize * 8, "| bytes:", b1.itemsize, "| range: -128 to 127")
print("int16 | bits:", b2.itemsize * 8 , "| bytes:", b2.itemsize, "| range: -32768 to 32767")
print("int32 | bits:", b3.itemsize * 8, "| bytes:", b3.itemsize, "| range: -2147483648 to 2147483647")