import tkinter as tk
from PIL import Image, ImageTk, ImageFilter

root = tk.Tk()
root.title("NIM - Nama")
root.geometry("500x450")

image_path = "cok.jpg" 
image = Image.open(image_path)
image = image.resize((400, 300))

blur = image.filter(ImageFilter.GaussianBlur(2))
photo = ImageTk.PhotoImage(blur)

label = tk.Label(root, image=photo)
label.pack()

root.mainloop()