from tkinter import *

from PIL import Image, ImageTk

root = Tk()
root.title('Adding Image')
root.geometry('900x900')

upload = Image.open("image.png")
image1 = ImageTk.PhotoImage(upload)
label = Label(root, image=image1, height=800, width=800)
label.place(x=0, y=0)
label2 = Label(root, text="A cute duck")
label2.place(x=0, y=0)

root.mainloop()