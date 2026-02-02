import ctypes

# load the library
lib = ctypes.CDLL("./tests/string_lib.dll")

# 1. create a mutable buffer
# we must encode the string to bytes (UTF-8 or ASCII)
original_text = "hello from python!"
buffer = ctypes.create_string_buffer(original_text.encode('utf-8'))

print(f"before C: {buffer.value.decode('utf-8')}")

# 2. pass the buffer to C
# ctypes passes a pointer to the start of this buffer automatically
lib.make_shouting(buffer)

# 3. read the modified memory
print(f"after C:  {buffer.value.decode('utf-8')}")