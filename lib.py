import tkinter as tk

window = tk.Tk()
window.title("Greeting App")
window.geometry("400x300")

def hello():
    name = entry.get()
    label.config(text="Hello " + name)

entry = tk.Entry(window)
entry.pack()

button = tk.Button(
    window,
    text="Click Me",
    command=hello
)
button.pack()

label = tk.Label(window, text="")
label.pack()

window.mainloop()
