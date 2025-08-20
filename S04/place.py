import customtkinter as ctk
import os

os.system('cls')

root = ctk.CTk()
root.geometry('900x400')

button = ctk.CTkButton(root, text='Test')
button.place(x=0, relwidth=0.3, relheight=0.1)

button2 = ctk.CTkButton(root, text='Test2', height=40)
button2.place(x=270, relwidth=0.3)

root.mainloop()