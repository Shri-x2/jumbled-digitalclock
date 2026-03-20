from tkinter import *
import random
from tkinter import messagebox
screen = Tk()
screen.title("Jumbled")
screen.geometry("700x600")
screen.resizable(True, True)
screen.attributes("-toolwindow", True)
screen.configure(bg="lightblue", border = "10", borderwidth = 5, relief = "ridge")
words = ["python", "computer", "calculator", "phone"]
Label(screen, text = "Welcome to Jumbled", bg = "white", fg = "blue").pack(pady = 20)
randomword = StringVar()
shuffleword = StringVar()
score = 0
count = 0
def order_of_values():

    global count
    count += 1
    r = random.choice(words)
    randomword.set(r) 
    sw = list(r)
    random.shuffle(sw)
    shuffleword.set("".join(sw))
    print(randomword.get(), shuffleword.get())

order_of_values()

def check():
    global score
    user = e.get().strip().lower()
    if count == 10:
        e.config(state = DISABLED)
        #l.config(text = str(score))
        shuffleword.set(score)
    else:
        if user == randomword.get():
            messagebox.showinfo("Check", "Correct!")
            score += 1
        else:
            messagebox.showerror("Check", "Incorrect")
        e.delete(0, END)
        if count < 10:
            order_of_values()
l = Label(screen, textvariable = shuffleword)
l.pack(pady = 20)

e = Entry(screen)
e.pack(pady = 20)
# for i in range(10):
#     order_of_values()

Button(screen, text = "Check", fg = "green", bg = "red", command = check).pack(pady = 20)

if score == 10:
    messagebox.showinfo("Score", "Game over, Score: " + str(score))

screen.mainloop()