import tkinter as tk
import random

window = tk.Tk()
window.geometry("300x200")
window.title("random number generator")

secret=random.randint(1,100)
attempts_left = 7 

def guess():
    pass

entry = tk.Entry(window)
entry.pack(pady=10)

Button = tk.Button(window, text='Click here', command=guess)
Button.pack(pady=10)

window.mainloop()