# MIX - LANGUAGE - APP

Create a small program that mix very different programming languages to put hand on .dll and things like this 

## Idea 

Mix high level language for abstract task like window display, annotation, ... and a low level programming language for fast computation

In the context of mixed-language applications:
-  **FFI (Foreign Function Interface)** is for **executing** code from another language. It enables a high-level language (like Python or Dart) to call functions and use libraries written in a lower-level language (like C, C++, or Rust)
- **Dill** is for **serializing** complex Python data structures to move them between processes or environments. Thiss a Python library that extends `pickle` to serialize almost any Python object (including nested functions and lambdas) into a byte stream for storage or transport.
---


|Feature|FFI (Foreign Function Interface)|Dill (Python Serialization)|
|---|---|---|
|**Primary Goal**|Interoperability (calling external code)|Data Persistence/Serialization|
|**Core Function**|Invoking C/C++/Rust functions|Saving/Loading Python object state|
|**Mechanism**|Dynamic binding, shared libraries (.so/.dll)|Byte-stream conversion (Pickling)|
|**Best For**|Performance boost, using native libraries|Sharing data between processes/nodes|
|**Data Types**|C-compatible types (int, float, ptr)|Almost all Python objects (closures, lambdas)|
|**Language Boundary**|High (e.g., Python to C)|Primarily within Python environments|



## Tuto
- use the ctypes library, which is built into Python and allows you to call functions in shared libraries (DLLs) directly

### Compile into a DLL
Need a compiler (like GCC via MinGW or the MSVC compiler). Run this in your terminal to create the shared library:

On Windows: ``gcc -shared -o <name_shared_lib>.dll <name_shared_lib>.c``

On Linux/Mac: ``gcc -shared -fPIC -o <name_shared_lib>.so <name_shared_lib>.c``

### Load the library
Use ``'./<name_shared_lib>.dll'`` on Windows or ``'./<name_shared_lib>.so'`` on Linux/Mac
```py
lib_path = os.path.abspath("<name_shared_lib>.dll")
my_lib = ctypes.CDLL(lib_path)
```

### Call function void
```py
my_lib.foo(a, b, c, ...)
```

Notes :
- Python integers are automatically converted to C ints for simple cases

### Handling Return Values
For functions that return values, it's good practice to define the ``restype``
```py
my_lib.foo.restype = ctypes.c_int
result = my_lib.foo(10, 5)
```

### List of numbers
- In Python, a "list" is a high-level object that stores pointers to other objects. 
- In C, an "array" is just a contiguous block of memory.

To bridge this gap, use pointers. Python needs to give C the memory address of the start of the array and tell C how many elements are in it (since C arrays don't "know" their own size)

```py
py_list = [1, 2, 3, 4, 5]
size = len(py_list)

# 1. create a C-style array type (An array of 'size' integers)
IntArrayType = ctypes.c_int * size

# 2. initialize the C-style array with our Python data
c_array = IntArrayType(*py_list)

print(f"Before C: {list(c_array)}")

# 3. pass the array to C
# C functions treat the array variable as a pointer to the first element
lib.foo_array(c_array, size)
```

Notes : 
When pass c_array to the C function, not sending the data itself; sending a **Memory Address**.

- Contiguous Memory: ``ctypes.c_int * size`` allocates a single, unbroken block of RAM. This is vital because C expects the next number to be exactly 4 bytes after the previous one.

- In-Place Modification: Because C has the pointer (the address), it modifies the actual memory Python is looking at. There is no "return" value needed; the data is changed at the source.

- Safety Warning: C doesn't check boundaries. If you told the C function the size was 10 but only allocated 5, C would happily keep writing into memory it doesn't own, likely causing a Segmentation Fault (crash).

### String
Create a mutable buffer, must encode the string to bytes (UTF-8 or ASCII)
```py
original_text = "hello from python!"
buffer = ctypes.create_string_buffer(original_text.encode('utf-8'))
```