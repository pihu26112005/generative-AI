import tkinter as tk
from PIL import Image, ImageTk

class RotatingEarthApp:
    def __init__(self, root):
        self.root = root
        self.root.title("Rotating Earth")

        self.canvas = tk.Canvas(root, width=400, height=400)
        self.canvas.pack()

        self.image = Image.open("C:\\Users\\piyush kumar\\Downloads\\earth.jpg") # Replace "earth.jpg" with the path to your Earth image
        self.photo = ImageTk.PhotoImage(self.image)

        self.earth = self.canvas.create_image(200, 200, image=self.photo)
        self.angle = 0

        self.root.after(10, self.rotate_earth)  # Schedule the rotation function

    def rotate_earth(self):
        self.image = self.image.rotate(1)  # Rotate the image by 1 degree
        self.photo = ImageTk.PhotoImage(self.image)
        self.canvas.itemconfig(self.earth, image=self.photo)
        self.angle += 1

        if self.angle == 360:
            self.angle = 0  # Reset angle to 0 after a full rotation

        self.root.after(10, self.rotate_earth)  # Schedule the rotation function again

if __name__ == "__main__":
    root = tk.Tk()
    app = RotatingEarthApp(root)
    root.mainloop()
