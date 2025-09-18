from tkinter import *
from tkinter import Tk 

tk = Tk()

# width x height
tk.geometry("600x400")
tk.minsize(200, 100)
tk.maxsize(700, 400)

# labels (text)

tk = Label(text="Welcome To My Widget!")

tk.pack()

tk.mainloop()