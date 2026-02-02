import ctypes

# load the library
lib = ctypes.CDLL("./tests/array_lib.dll")

# prepare our data
py_list = [1, 2, 3, 4, 5]
size = len(py_list)

# 1. Create a C-style array type (An array of 'size' integers)
IntArrayType = ctypes.c_int * size

# 2. Initialize the C-style array with our Python data
c_array = IntArrayType(*py_list)

print(f"Before C: {list(c_array)}")

# 3. Pass the array to C
# c functions treat the array variable as a pointer to the first element
lib.double_array(c_array, size)

print(f"After C:  {list(c_array)}")