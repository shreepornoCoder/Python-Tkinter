from tkinter import *
from tkinter import Tk

root = Tk()

# screen size
root.geometry("800x600")
root.minsize(600, 500)

# adding image
photo = PhotoImage(file="Begining\image_label\images\chess_achievement.PNG")

# converting images into label
photo_label = Label(image=photo)

photo_label.pack()
root.mainloop()