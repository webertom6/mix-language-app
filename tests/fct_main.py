import ctypes
import os

# 1. load the library
# use './fct_lib.dll' on Windows or './fct_lib.so' on Linux/Mac
lib_path = os.path.abspath("./tests/fct_lib.dll")
my_lib = ctypes.CDLL(lib_path)

# 2. call the simple function
# python integers are automatically converted to C ints for simple cases
my_lib.hello_from_c(42)

# 3. handling return values
# for functions that return values, it's good practice to define the restype
my_lib.add_numbers.restype = ctypes.c_int
result = my_lib.add_numbers(10, 5)

print(f"result from C 'add_numbers' function: {result}")