from tkinter import *

window = Tk()
window.title("Калькулятор")
window.geometry("360x780")
window.configure(bg="black")

def input_into_entry(symbol):
    entry.insert(END, symbol)

def clear():
    entry.delete(0, END)


def count_result():
    text = entry.get()
    result = 0
    if "+" in text:
        splitted_text = text.split("+")
        x = float(splitted_text[0])
        y = float(splitted_text[1])
        result = x+y
    if "-" in text:
        splitted_text = text.split("-")
        x = float(splitted_text[0])
        y = float(splitted_text[1])
        result = x-y
    if ":" in text:
        splitted_text = text.split(":")
        x = float(splitted_text[0])
        y = float(splitted_text[1])
        result = x/y
    if "*" in text:
        splitted_text = text.split("*")
        x = float(splitted_text[0])
        y = float(splitted_text[1])
        result = x*y
    clear()
    entry.insert(0, result)






entry = Entry (window, width=32, bg = "green", fg = "black", font = ("Arial", 18))
entry.place(x = 38, y = 30, width = 290, height = 40)

btn1 = Button(window, font = ("Arial", 25), bg = "green", fg = "black", text = "1", command = lambda : input_into_entry("1"))
btn1.place(x = 25, y = 100, width = 100, height = 100)

btn1 = Button(window, font = ("Arial", 25),  bg = "green", fg = "black", text = "2", command = lambda : input_into_entry("2"))
btn1.place(x = 135, y = 100, width = 100, height = 100)

btn1 = Button(window, font = ("Arial", 25),  bg = "green", fg = "black", text = "3", command = lambda : input_into_entry("3"))
btn1.place(x = 245, y = 100, width = 100, height = 100)

btn1 = Button(window, font = ("Arial", 25),  bg = "green", fg = "black", text = "4", command = lambda : input_into_entry("4"))
btn1.place(x = 25, y = 210, width = 100, height = 100)

btn1 = Button(window, font = ("Arial", 25),  bg = "green", fg = "black", text = "5", command = lambda : input_into_entry("5"))
btn1.place(x = 135, y = 210, width = 100, height = 100)

btn1 = Button(window, font = ("Arial", 25),  bg = "green", fg = "black", text = "6", command = lambda : input_into_entry("6"))
btn1.place(x = 245, y = 210, width = 100, height = 100)

btn1 = Button(window, font = ("Arial", 25),  bg = "green", fg = "black", text = "7", command = lambda : input_into_entry("7"))
btn1.place(x = 25, y = 320, width = 100, height = 100)

btn1 = Button(window, font = ("Arial", 25),  bg = "green", fg = "black", text = "8", command = lambda : input_into_entry("8"))
btn1.place(x = 135, y = 320, width = 100, height = 100)

btn1 = Button(window, font = ("Arial", 25),  bg = "green", fg = "black", text = "9", command = lambda : input_into_entry("9"))
btn1.place(x = 245, y = 320, width = 100, height = 100)

btn1 = Button(window, font = ("Arial", 25),  bg = "green", fg = "black", text = "+", command = lambda : input_into_entry("+"))
btn1.place(x = 25, y = 540, width = 100, height = 100)

btn1 = Button(window, font = ("Arial", 25),  bg = "green", fg = "black", text = "-", command = lambda : input_into_entry("-"))
btn1.place(x = 135, y = 540, width = 100, height = 100)

btn1 = Button(window,  font = ("Arial", 25),  bg = "green", fg = "black", text = "x", command = lambda : input_into_entry("*"))
btn1.place(x = 245, y = 540, width = 100, height = 100)

btn1 = Button(window, font = ("Arial Black", 25),  bg = "green", fg = "black", text = ":", command = lambda : input_into_entry(":"))
btn1.place(x = 245, y = 650, width = 100, height = 100)

btn1 = Button(window, font = ("Arial", 25),  bg = "green", fg = "black", text = "=", command = count_result)
btn1.place(x = 25, y = 650, width = 100, height = 100)

btn1 = Button(window, font = ("Arial", 25),  bg = "green", fg = "black", text = "0", command = lambda : input_into_entry("0"))
btn1.place(x = 135, y = 430, width = 100, height = 100)

btn1 = Button(window, font = ("Arial", 25),  bg = "green", fg = "black", text = "00", command = lambda : input_into_entry("00"))
btn1.place(x = 25, y = 430, width = 100, height = 100)

btn1 = Button(window, font = ("Arial", 25),  bg = "green", fg = "black", text = ".", command = lambda : input_into_entry("."))
btn1.place(x = 245, y = 430, width = 100, height = 100)

btn1 = Button(window, font = ("Arial", 25),  bg = "green", fg = "black", text = "CE", command = clear)
btn1.place(x = 135, y = 650, width = 100, height = 100)



window.mainloop()