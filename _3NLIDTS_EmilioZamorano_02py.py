from tkinter import *
import tkinter as ttk

ventana = Tk()
ventana.title("hola mundo tkinter")
ventana.geometry("420x420")
boton = ttk.Button(text="hola mundo 3N!!")
boton.place(x=120,y=140)

ventana.mainloop()