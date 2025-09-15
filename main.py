import tkinter as tk

def on_set_btn_click():
    label.config(text=txt_entry.get())

def on_clear_btn_click():
    label.config(text="")

root = tk.Tk()
root.geometry("300x300")
root.title("Simple Tkinter App")

txt_entry = tk.Entry(root)
txt_entry.pack(side="top", expand=True)

frame = tk.Frame(root)
frame.pack(side="top", expand=True, fill='both')

btn_set = tk.Button(frame, text="SET", width=10, command=on_set_btn_click)
btn_set.pack(side="left", expand=True)

btn_clear = tk.Button(frame, text="CLEAR", width=10, command=on_clear_btn_click)
btn_clear.pack(side="right", expand=True)

label = tk.Label(root, text="tu jest label")
label.pack(side="top", expand=True)

root.mainloop()