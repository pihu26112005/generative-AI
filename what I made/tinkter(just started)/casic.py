import tkinter as tk

class ResponsiveApp:
    def __init__(self, root):
        self.root = root
        self.root.title("Responsive App")

        self.canvas = tk.Canvas(root, width=400, height=400)
        self.canvas.pack()

        # Bind the left mouse click event to the handle_click function
        self.canvas.bind("<Button-1>", self.handle_click)

    def handle_click(self, event):
        x, y = event.x, event.y
        print(f"Clicked at ({x}, {y})")

if __name__ == "__main__":
    root = tk.Tk()
    app = ResponsiveApp(root)
    root.mainloop()
