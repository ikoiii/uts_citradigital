import tkinter as tk
from PIL import Image, ImageTk, ImageFilter

root = tk.Tk()
root.title("231011401871 - Angger Bayu Sentiko")
root.geometry("500x450")

image_path = "cok.jpg" 

image = Image.open(image_path)
image1 = image.rotate(90, expand =True)
image2 = image.rotate(180, expand =True)

image = image.resize((200, 100))
image1 = image1.resize((200, 100))
image2 = image2.resize((200, 100))

photo = ImageTk.PhotoImage(image)
photo1 = ImageTk.PhotoImage(image1)
photo2 = ImageTk.PhotoImage(image2)

label = tk.Label(root, image=photo) 
label1 = tk.Label(root, image=photo1)
label2 = tk.Label(root, image=photo2)

label.pack()
label1.pack()
label2.pack()

root.mainloop()