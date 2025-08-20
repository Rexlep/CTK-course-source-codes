import customtkinter as ctk
import os

os.system('cls')

def change_option_color(value):
    if value == 'red':
        option_menu.configure(fg_color='red')
    elif value == 'green':
        option_menu.configure(fg_color='green')
    else:
        option_menu.configure(fg_color='blue') 



root = ctk.CTk()
root.geometry('600x500')

option = ['red', 'green', 'blue']

option_var = ctk.StringVar(value='select')
option_menu = ctk.CTkOptionMenu(
    master=root,
    values=option, 
    variable=option_var,
    command=change_option_color,

    # dropdown_fg_color='red',
    # button_hover_color='green',
    # button_color="#05FF72",
    # dropdown_text_color='gray',
    # dropdown_hover_color='black'

    )
option_menu.pack()

root.mainloop()