from tkinter import*
window = Tk()

foods = ["pizza", "hamburger", "hotdog", "refri", "other"]

listbox = Listbox(window, font=("Impact", 30), selectmode=MULTIPLE)
listbox.pack()
for food in foods:
    listbox.insert(END, food)

button = Button(window, text="Request that the order be sent.", command=lambda: print("order being delivered"))
button.pack()

window.mainloop()