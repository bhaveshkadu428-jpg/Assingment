import numpy as np

# que no 1
arr = np.array([10,20,30,40,50])
a = arr.astype(np.float32)
print(arr)
print(a)
print(arr.dtype)
print(a.dtype)

# que no 2
arr = np.array([100,200,300,400])
a = arr.astype(np.float64)
print(arr.dtype)
print(a.dtype)

# que no 3
arr = np.array([10.5, 20.5, 30.5, 40.5])
a = arr.astype(np.int32)
print(arr)
print(a)

# que no 4
arr = np.array([5.8, 10.4, 15.9, 20.2])
a = arr.astype(np.int64)
print("Original value :",arr)
print("Converted value :",a)

# que no 5
arr = np.array([10,20,30,40],dtype=np.int32)
a = arr.astype(np.float32)
print(arr.dtype)
print(a.dtype)

# que no 6
arr = np.array([1.25, 2.50, 3.75, 4.25])
a = arr.astype(np.float32)
print(arr.dtype)
print(a.dtype)

# que no 7
arr = np.array([10,20,30])
dtype_1 = arr.dtype
a = arr.astype(np.float32)
dtype_2 = arr.dtype
print(dtype_1 == dtype_2)

# que no 8
arr = np.array([7.8,9.6,12.4,15.9])
a = arr.astype(np.int32)
print(arr)
print(a)
loss = arr - a             # here arr is an original array and 'a' is converted array
print("data loss :",loss)

print()
# que no 9
arr = np.array([10,20,30,40])
print(arr, arr.dtype)
op1_arr = arr.astype(np.float32)
print(op1_arr)
print(op1_arr.dtype)
op2_arr = op1_arr.astype(np.float64)
print(op2_arr)
print(op2_arr.dtype)
op3_arr = op2_arr.astype(np.int32)
print(op3_arr)
print(op3_arr.dtype)


# que no 10
arr = np.array([10.75, 20.50, 30.25, 40.90])
a = arr.astype(np.int32)
print("Original Array :",arr)
print("Original Array data type :",arr.dtype)
print("Converted Array :",a)
print("Converted Array data type :",a.dtype)

# When converting from decimal numbers (float) to whole numbers (int32),
# the digits after the decimal point are removed because integers cannot store decimals.
# It just cuts them off instead of rounding (for example, 40.90 becomes 40).


# que no 11
arr = np.array([10,20,30,40,50])
a = arr.astype(np.float32)
print(arr)
print(arr.dtype)
print(a)
print(a.dtype)

# que no 12
arr = np.array([100, 200, 300, 400])
a = arr.astype(np.float64)
print(arr.dtype)
print(a.dtype)

# que no 13
arr = np.array([10.5, 20.5, 30.5, 40.5])
a = arr.astype(np.int32)
print(arr)
print(a)

# que no 14
arr = np.array([5.8, 10.4, 15.9, 20.2])
a = arr.astype(np.int64)
print(arr)
print(a)

# que no 15
arr = np.array([10,20,30,40],dtype=np.int32)
a = arr.astype(np.float32)
print("dtype Before Conversion :",arr.dtype)
print("dtype After Conversion :",a.dtype)

# que no 16
arr = np.array([1.25, 2.50, 3.75, 4.25])
a = arr.astype(np.float32)
print(arr.dtype)
print(a.dtype)

# que no 17
arr = np.array([10, 20, 30])
og_dtype_1 = arr.dtype
a = arr.astype(np.float32)
og_dtype_2 = arr.dtype
print(og_dtype_1 == og_dtype_2)

# que no 18
arr = np.array([7.8, 9.6, 12.4, 15.9])
a = arr.astype(np.int32)
print(arr)
print(a)
print(arr-a)

# que no 19
arr = np.array([10, 20, 30, 40])
print(arr,arr.dtype)
arr_1 = arr.astype(np.float32)
print(arr_1,arr_1.dtype)
arr_2 = arr_1.astype(np.float64)
print(arr_2,arr_2.dtype)
arr_3 = arr_2.astype(np.int32)
print(arr_3,arr_3.dtype)

# que no 20
arr = np.array([10.75, 20.50, 30.25, 40.90])
a = arr.astype(np.int32)
print(arr,arr.dtype)
print(a,a.dtype)

# When converting from decimal numbers (float) to whole numbers (int32),
# the digits after the decimal point are removed because integers cannot store decimals.
# It just cuts them off instead of rounding (for example, 40.90 becomes 40).

