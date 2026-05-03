from tkinter import *
from tkinter.ttk import *
import time
screen = Tk()
screen.geometry("450x500")
screen.title("progress bar")
progress=Progressbar(screen,orient=HORIZONTAL,length=100)
def bar():
    progress["value"]=10
    screen.update_idletasks()
    time.sleep(1)
    progress["value"]=20
    screen.update_idletasks()
    time.sleep(1)
    progress["value"]=40
    screen.update_idletasks()
    time.sleep(1)
    progress["value"]=80
    screen.update_idletasks()
    time.sleep(1)
    progress["value"]=100
progress.pack(pady=10)
start=Button(screen,text="Start",command=bar).place(x=0,y=20)

spin=Spinbox(screen,from_=0,to=10)
spin.pack(pady=50)

mainloop()
    