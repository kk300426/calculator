import tkinter as tk
import math

# ---------- Functions ----------
def button_click(item):
    current = entry.get()
    entry.delete(0, tk.END)
    entry.insert(0, current + str(item))

def clear():
    entry.delete(0, tk.END)

def equal():
    try:
        expression = entry.get()
        result = str(eval(expression, {"_builtins": None}, math.dict_))
        entry.delete(0, tk.END)
        entry.insert(0, result)
    except:
        entry.delete(0, tk.END)
        entry.insert(0, "Error")

# Switch between modes
def set_mode(mode):
    global current_mode
    current_mode = mode
    build_buttons()

def build_buttons():
    for widget in frame.winfo_children():
        widget.destroy()

    if current_mode == "Standard":
        btns = [
            ("7",1,0),("8",1,1),("9",1,2),("/",1,3),
            ("4",2,0),("5",2,1),("6",2,2),("*",2,3),
            ("1",3,0),("2",3,1),("3",3,2),("-",3,3),
            ("0",4,0),(".",4,1),("=",4,2),("+",4,3),
            ("C",5,0)
        ]
    else:  # Scientific
        btns = [
            ("7",1,0),("8",1,1),("9",1,2),("/",1,3),
            ("4",2,0),("5",2,1),("6",2,2),("*",2,3),
            ("1",3,0),("2",3,1),("3",3,2),("-",3,3),
            ("0",4,0),(".",4,1),("=",4,2),("+",4,3),
            ("C",5,0),("(",5,1),(")",5,2),("%",5,3),
            ("sin",6,0),("cos",6,1),("tan",6,2),("sqrt",6,3),
            ("log",7,0),("exp",7,1),("pi",7,2),("e",7,3),
            ("^",8,0)
        ]

    for (text,row,col) in btns:
        if text == "=":
            btn = tk.Button(frame, text=text, width=7, height=2, command=equal)
        elif text == "C":
            btn = tk.Button(frame, text=text, width=7, height=2, command=clear)
        elif text == "sin":
            btn = tk.Button(frame, text=text, width=7, height=2,
                            command=lambda: button_click("math.sin(math.radians("))
        elif text == "cos":
            btn = tk.Button(frame, text=text, width=7, height=2,
                            command=lambda: button_click("math.cos(math.radians("))
        elif text == "tan":
            btn = tk.Button(frame, text=text, width=7, height=2,
                            command=lambda: button_click("math.tan(math.radians("))
        elif text == "sqrt":
            btn = tk.Button(frame, text=text, width=7, height=2,
                            command=lambda: button_click("math.sqrt("))
        elif text == "log":
            btn = tk.Button(frame, text=text, width=7, height=2,
                            command=lambda: button_click("math.log10("))
        elif text == "exp":
            btn = tk.Button(frame, text=text, width=7, height=2,
                            command=lambda: button_click("math.exp("))
        elif text == "pi":
            btn = tk.Button(frame, text=text, width=7, height=2,
                            command=lambda: button_click(str(math.pi)))
        elif text == "e":
            btn = tk.Button(frame, text=text, width=7, height=2,
                            command=lambda: button_click(str(math.e)))
        elif text == "^":
            btn = tk.Button(frame, text=text, width=7, height=2,
                            command=lambda: button_click("**"))
        else:
            btn = tk.Button(frame, text=text, width=7, height=2,
                            command=lambda t=text: button_click(t))
        btn.grid(row=row, column=col, padx=5, pady=5)


# ---------- Main Window ----------
root = tk.Tk()
root.title("Convertible Calculator")
root.geometry("400x600")

# Entry field
entry = tk.Entry(root, font=("Arial", 20), bd=8, relief="ridge", justify="right")
entry.pack(fill="both", ipadx=8, ipady=8, pady=10)

# Button Frame
frame = tk.Frame(root)
frame.pack()

# Menu for modes
menubar = tk.Menu(root)
mode_menu = tk.Menu(menubar, tearoff=0)
mode_menu.add_command(label="Standard", command=lambda: set_mode("Standard"))
mode_menu.add_command(label="Scientific", command=lambda: set_mode("Scientific"))
menubar.add_cascade(label="Mode", menu=mode_menu)
root.config(menu=menubar)

# Start in Standard Mode
current_mode = "Standard"
build_buttons()

root.mainloop()