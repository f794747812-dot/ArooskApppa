from tkinter import *


window = Tk()
window.title("First Application")
window.geometry('400x500')
w = window.winfo_screenwidth()
h = window.winfo_screenwidth()
print(w , h)
window.geometry(f'{w}x{h}+0+0')
window.resizable(width=False, height=True)

Label_hello=Label(window, text="Hello World!", foreground='green',background='yellow', width=10, height=3,font=('Tahoma',16))
Label_hello.pack()

Label_iran=Label(window, text="Iran", foreground='green',background='gray', width=10 , height=3,font=('Tahoma',16))
Label_iran.pack()

def btn_push():
    print("Click!")


btn = Button(window, text="Click me!",command=btn_push)
btn.pack()


window.mainloop()