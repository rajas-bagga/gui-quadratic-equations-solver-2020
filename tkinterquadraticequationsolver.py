from tkinter import *
from math import sqrt
from tkinter import messagebox

root = Tk()
root.title("Quadratic equation solver")
root.resizable(0, 0)

label_a = Label(text="Enter a", font="calibiri 20 bold", padx=10, pady=10)
label_b = Label(text="Enter b", font="calibiri 20 bold", padx=10, pady=10)
label_c = Label(text="Enter c", font="calibiri 20 bold", padx=10, pady=10)
Label(text="", font="calibiri 20 bold").grid(row=3, column=0)
label_ans1 = Label(text="Answer 1:", font="calibiri 20 bold", padx=10, pady=10)
label_ans2 = Label(text="Answer 2:", font="calibiri 20 bold", padx=10, pady=10)


def answer1():
    try:
        a = entry_a.get()
        b = entry_b.get()
        c = entry_c.get()

        a = int(a)
        b = int(b)
        c = int(c)

        dis = (b**2 - (4 * a * c))

        if dis < 0:
            messagebox.showwarning("Warning", "Invalid Input!\n Discriminant cannot be less than 0")
        else:
            ans = (-b + sqrt(dis))/(2 * a)
            entry_ans1.insert(0, ans)

        a = entry_a.get()
        b = entry_b.get()
        c = entry_c.get()

        a = int(a)
        b = int(b)
        c = int(c)

        dis = (b ** 2 - (4 * a * c))

        if dis < 0:
            messagebox.showwarning("Warning", "Invalid Input!\n Discriminant cannot be less than 0")
        else:
            ans = (-b - sqrt(dis)) / (2 * a)
            entry_ans2.insert(0, ans)
    except ValueError:
        messagebox.showerror("Value Error", "Invalid Input!")


def clear():
    entry_a.delete(0, END)
    entry_b.delete(0, END)
    entry_c.delete(0, END)
    entry_ans1.delete(0, END)
    entry_ans2.delete(0, END)


label_a.grid(row=0, column=0)
label_b.grid(row=1, column=0)
label_c.grid(row=2, column=0)
label_ans1.grid(row=4, column=0)
label_ans2.grid(row=5, column=0)

entry_a = Entry(font="calibiri 20 bold", fg="dark blue")
entry_b = Entry(font="calibiri 20 bold", fg="dark blue")
entry_c = Entry(font="calibiri 20 bold", fg="dark blue")
entry_ans1 = Entry(font="calibiri 20 bold", fg="green")
entry_ans2 = Entry(font="calibiri 20 bold", fg="green")

entry_a.grid(row=0, column=1, padx=15)
entry_b.grid(row=1, column=1, padx=15)
entry_c.grid(row=2, column=1, padx=15)
entry_ans1.grid(row=4, column=1, padx=15, pady=15)
entry_ans2.grid(row=5, column=1, padx=15, pady=15)

button_ans1 = Button(text="Get Answer!", font="calibiri 20 bold", command=answer1)
button_clear = Button(text="Clear!", font="calibiri 20 bold", command=clear)
button_ans1.grid(row=6, column=1, pady=15)
button_clear.grid(row=6, column=0)


root.mainloop()
