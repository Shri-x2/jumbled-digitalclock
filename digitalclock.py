from tkinter import *
from time import strftime, sleep
screen = Tk()
screen.title("DIGITAL CLOCK")
screen.geometry("700x600")
screen.resizable(True, True)
screen.attributes("-toolwindow", True)
screen.configure(bg="lightblue", border = "10", borderwidth = 5, relief = "ridge")
def timecheck():
    print(strftime("%I:%M:%S %p"))
    a = strftime("%I:%M:%S %p")
    l.config(text = a, font = "Consolas 44 bold")
    l.after(1,timecheck)
l= Label(screen, text = "Time will be displayed")
l.pack()
timecheck()
screen.mainloop()