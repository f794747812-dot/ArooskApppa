import tkinter
from cProfile import label
from tkinter import *
from tkinter.ttk import Combobox
import  sqlite3

window = Tk()
window.title("Software Project")
window.geometry("800x800")
window.resizable(False, False)
window.config(bg="SeaGreen1")

def create_user():

    user_window=Toplevel(window, height=300, width=300)




bg_image= PhotoImage(file="back.png")
bg_label = Label(window, image=bg_image , width=400 , height=600)
bg_label.pack(fill=BOTH, expand=True,side=TOP)

menubar = Menu(window)
window.configure(menu=menubar)
user_menu = Menu(menubar , tearoff=0)
user_menu.add_command(label="افزودن کاربر جدید" )
user_menu.add_command(label="ویرایش کاربر")
user_menu.add_command(label="حذف کاربر")
menubar.add_cascade(label= "کاربر" , menu=user_menu)

food_menu = Menu(menubar, tearoff=0)
food_menu.add_command(label="افزودن عروسک جدید")
food_menu.add_command(label="ویرایش عروسک ")
food_menu.add_command(label="حذف عروسک")
menubar.add_cascade(label= "عروسک" , menu=food_menu)


window.mainloop()