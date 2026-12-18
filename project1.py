from itertools import cycle
from PIL import Image, ImageTk
import time
import tkinter as tk

root =tk.Tk()
root.title("image slidedhow viewer")

image_paths=[
    r"C:\Users\Lenovo\Downloads\cca49a226af17dab77d1c6acb9025691.jpg",
    r"C:\Users\Lenovo\Downloads\gadhesh ji.jpg",
    r"C:\Users\Lenovo\Downloads\anime image.jpg",
    r"C:\Users\Lenovo\Downloads\radha image.jpg",
]
image_size=(1000,1000)
images=[Image.open(path). resize(image_size) for path in image_paths ]
photo_images=[ImageTk.PhotoImage(image) for image in images]

label=tk.Label(root)
label.pack()

def update_image():
    for photo_image in photo_images:
        label.config(image=photo_image)
        label.update()
        time.sleep(4)

slideshow =cycle(photo_images)

def start_slideshow():
    for _ in range (len(image_paths)):
        update_image()

play_button=tk.Button(root, text='play slideshow',command=start_slideshow)
play_button.pack()
root.mainloop()     