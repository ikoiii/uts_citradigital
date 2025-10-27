from tkinter import *
from tkinter import ttk, filedialog
from PIL import ImageTk, Image, ImageEnhance, ImageFilter
import os

def displayImage(img):
    global panel, tk_img
    tk_img = ImageTk.PhotoImage(img)
    panel.config(image=tk_img)
    panel.image = tk_img

def blur():
    global img
    img = img.filter(ImageFilter.GaussianBlur(6))
    displayImage(img)

def rotate():
    global img
    img = img.rotate(90, expand=True)
    displayImage(img)

def biner():
    global img
    img = img.convert("L").point(lambda x: 255 if x > 128 else 0)
    displayImage(img)

def rgb():
    global img
    r, g, b = img.split()
    img_rgb = Image.merge("RGB", (r, g.point(lambda _: 0), b.point(lambda _: 0)))
    displayImage(img_rgb)

def cmyk():
    global img
    r, g, b = img.split()
    img_cmyk = Image.merge("RGB", (r.point(lambda _: 0), g, b))
    displayImage(img_cmyk)

def grayscale():
    global img
    img = img.convert("L").resize((600, 700))
    displayImage(img)

def Uploadimg():
    global img
    file_path = filedialog.askopenfilename()
    if file_path:
        img = Image.open(file_path).resize((600, 700))
        displayImage(img)

layar = Tk()
lebar = layar.winfo_screenwidth()
tinggi = layar.winfo_screenheight()
layar.geometry(f"{lebar}x{tinggi}")
layar.title("UTS _ NIM _ Nama ")
layar.configure(bg="#B6BC8F")

img = Image.new("RGB", (500, 600), "white")

tk_img = ImageTk.PhotoImage(img)
panel = Label(layar, image=tk_img)
panel.grid(row=0, column=0, rowspan=12, padx=50, pady=50)

btnUpload = Button(layar, text="Upload Gambar", width=20, command=Uploadimg, bg="gray", fg="white")
btnUpload.place(x=805, y=35)

btnBlur = Button(layar, text="Gaussian Blur", width=20, command=blur, bg="gray", fg="white")
btnBlur.place(x=805, y=70)

btnRotate = Button(layar, text="Rotate", width=20, command=rotate, bg="gray", fg="white")
btnRotate.place(x=805, y=105)

btnBiner = Button(layar, text="Citra Biner", width=20, command=biner, bg="gray", fg="white")
btnBiner.place(x=805, y=140)

btnRGB = Button(layar, text="Pemisahan Warna (RGB)", width=20, command=rgb, bg="gray", fg="white")
btnRGB.place(x=805, y=175)

btnCMYK = Button(layar, text="Pemisahan Warna (CMYK)", width=20, command=cmyk, bg="gray", fg="white")
btnCMYK.place(x=805, y=210)

btnGray = Button(layar, text="Grayscale", width=20, command=grayscale, bg="gray", fg="white")
btnGray.place(x=805, y=245)

layar.mainloop()
