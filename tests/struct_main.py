import ctypes

# 1. define the python equivalent of the c struct
class Player(ctypes.Structure):
    _fields_ = [
        ("id", ctypes.c_int),
        ("x", ctypes.c_float),
        ("y", ctypes.c_float)
    ]

# load the library
lib = ctypes.CDLL("./tests/struct_lib.dll")

# 2. create the "object" in python
hero = Player(id=1, x=10.0, y=10.0)

print(f"before C: ({hero.x}, {hero.y})")

# 3. pass by reference (pointer)
# use ctypes.byref() to pass the memory address of our struct
lib.move_player(ctypes.byref(hero), ctypes.c_float(5.5), ctypes.c_float(2.0))

print(f"after C:  ({hero.x}, {hero.y})")