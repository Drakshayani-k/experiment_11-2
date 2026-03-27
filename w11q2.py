#24331A05D4
#GUI application using Label, Entry and Button widgets
from tkinter import *
def show_message():
    name=entry.get()
    result_label.config(text="Hello " + name)
root=Tk()
root.title("Simple GUI Application")
root.geometry("300x200")
label=Label(root,text="Enter your name:")
label.pack()
entry=Entry(root)
entry.pack()
button=Button(root,text="Submit",command=show_message)
button.pack()
result_label=Label(root,text="")
result_label.pack()
root.mainloop()