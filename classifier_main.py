import tkinter as tk
from tkinter import filedialog
import numpy as np
import ctypes
from PIL import Image, ImageOps

class DigitApp:
    def __init__(self, root):
        self.root = root
        self.root.title("Digit classifier FFI")
        
        # Load C Library
        self.lib = ctypes.CDLL("./classifier_lib.dll")
        # doesn't copy the data; it gives C the actual memory address of the NumPy array
        self.lib.classify_digit.argtypes = [np.ctypeslib.ndpointer(dtype=np.int32), ctypes.c_int, ctypes.c_int]
        # return type
        self.lib.classify_digit.restype = ctypes.c_int

        self.grid_size = 28
        self.pixel_size = 15
        self.data = np.zeros((self.grid_size, self.grid_size), dtype=np.int32)

        # --- UI Layout ---
        # Top: File Import
        self.btn_load = tk.Button(root, text="Import 28x28 Image", command=self.load_image)
        self.btn_load.pack(fill=tk.X)

        # Middle: Drawing Panel & Result
        self.main_frame = tk.Frame(root)
        self.main_frame.pack()

        self.canvas = tk.Canvas(self.main_frame, width=self.grid_size*self.pixel_size, 
                               height=self.grid_size*self.pixel_size, bg="white")
        self.canvas.grid(row=0, column=0)
        self.canvas.bind("<B1-Motion>", self.paint)

        self.res_label = tk.Label(self.main_frame, text="Result:\n?", font=("Arial", 24), width=10)
        self.res_label.grid(row=0, column=1)

        # Bottom: Actions
        self.btn_classify = tk.Button(root, text="Classify (Send to C)", command=self.send_to_c, bg="green", fg="white")
        self.btn_classify.pack(fill=tk.X)
        
        self.btn_clear = tk.Button(root, text="Clear", command=self.clear_grid)
        self.btn_clear.pack(fill=tk.X)

    def paint(self, event):
        # convert pixel coordinates to grid coordinates
        x, y = event.x // self.pixel_size, event.y // self.pixel_size
        if 0 <= x < self.grid_size and 0 <= y < self.grid_size:
            self.data[y, x] = 1
            # draw on canvas, fill grid cell
            self.canvas.create_rectangle(x*self.pixel_size, y*self.pixel_size, 
                                         (x+1)*self.pixel_size, (y+1)*self.pixel_size, fill="black")

    def load_image(self):
        path = filedialog.askopenfilename()
        if path:
            img = Image.open(path).convert('L').resize((28, 28))
            # invert colors: white background, black digit
            img = ImageOps.invert(img) 
            self.data = (np.array(img) > 128).astype(np.int32)
            self.redraw_from_data()

    def redraw_from_data(self):
        # draw the image based on the imported data
        self.canvas.delete("all")
        for y in range(self.grid_size):
            for x in range(self.grid_size):
                if self.data[y, x] == 1:
                    self.canvas.create_rectangle(x*self.pixel_size, y*self.pixel_size, 
                                                 (x+1)*self.pixel_size, (y+1)*self.pixel_size, fill="black")

    def clear_grid(self):
        self.data.fill(0)
        self.canvas.delete("all")
        self.res_label.config(text="Result:\n?")

    def send_to_c(self):
        # Pass the numpy array directly to C
        # NumPy array must be contiguous for C to read it correctly
        result = self.lib.classify_digit(np.ascontiguousarray(self.data), self.grid_size, self.grid_size)
        self.res_label.config(text=f"Result:\n{result}")

if __name__ == "__main__":
    root = tk.Tk()
    app = DigitApp(root)
    root.mainloop()