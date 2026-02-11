import tkinter

button_values = [
    ["AC", "+/-", "%", "/"],
    ["7", "8", "9", "*"],
    ["4", "5", "6", "-"],
    ["1", "2", "3", "+"],
    ["0", ".", "√", "="]
]

right_symbols = ["/", "*", "-", "+", "="]
top_symbols = ["AC", "+/-", "%"]

color_light_gray = "#D4D4D2"
color_black = "#1C1C1C"
color_gray = "#505050"
color_orange = "#FF9500"
color_white = "white"

window = tkinter.Tk()
window.title("calculator")
window.resizable(False, False)

frame = tkinter.Frame(window)
label = tkinter.Label(
    frame,
    font=("Arial", 45),
    text="0",
    background=color_black,
    foreground=color_white,
    anchor="e",
    width=4
)
label.grid(row=0, column=0, columnspan=4, sticky="we")

# ----------- LOGIQUE CALCULATRICE -----------
a = ""
b = ""
operator = None

def calculate():
    global a, b, operator
    try:
        expression = a + operator + b
        result = str(eval(expression))
        return result
    except:
        return "Error"

def button_clicked(value):
    global a, b, operator

    # -------- Boutons spéciaux --------
    if value == "AC":
        a = ""
        b = ""
        operator = None
        label.config(text="0")
        return

    if value == "+/-":
        if operator is None:
            a = str(-float(a)) if a else "0"
            label.config(text=a)
        else:
            b = str(-float(b)) if b else "0"
            label.config(text=b)
        return

    if value == "%":
        if operator is None:
            a = str(float(a) / 100)
            label.config(text=a)
        else:
            b = str(float(b) / 100)
            label.config(text=b)
        return

    # -------- Opérateurs --------
    if value in ["/", "*", "-", "+"]:
        if a == "":
            return
        operator = value
        label.config(text="0")
        return

    if value == "=":
        if a != "" and b != "" and operator is not None:
            result = calculate()
            label.config(text=result)
            a = result
            b = ""
            operator = None
        return

    # -------- Nombres et . --------
    if operator is None:   # on remplit a
        if value == "." and "." in a:
            return

        if a == "0" and value != ".":
            a = value
        else:
            a += value

        label.config(text=a)

    else:                 # on remplit b
        if value == "." and "." in b:
            return

        if b == "0" and value != ".":
            b = value
        else:
            b += value

        label.config(text=b)

# ----------- CREATION DES BOUTONS -----------
for row in range(len(button_values)):
    for col in range(len(button_values[row])):
        value = button_values[row][col]
        if value == "":
            continue

        button = tkinter.Button(
            frame,
            text=value,
            font=("Arial", 25),
            width=5,
            height=1,
            command=lambda value=value: button_clicked(value)
        )

        if value in top_symbols:
            button.config(foreground=color_black, background=color_light_gray)
        elif value in right_symbols:
            button.config(foreground=color_white, background=color_orange)
        else:
            button.config(foreground=color_white, background=color_gray)

        button.grid(row=row+1, column=col, sticky="we")

frame.pack()

# -------- CENTRER FENÊTRE --------
window.update()
window_width = window.winfo_width()
window_height = window.winfo_height()
screen_width = window.winfo_screenwidth()
screen_height = window.winfo_screenheight()

window.geometry(f"{window_width}x{window_height}+{(screen_width-window_width)//2}+{(screen_height-window_height)//2}")

window.mainloop()
