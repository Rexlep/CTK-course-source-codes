import customtkinter as ctk

root = ctk.CTk()
root.geometry('600x500')

def switch_event():
    print('Value: ', switch_var.get())


switch_var = ctk.StringVar(value='off')
switch = ctk.CTkSwitch(root, text='TEST', button_color="#FF0000", button_hover_color="#9C0404", progress_color="#F9F9F9",
                       variable=switch_var, onvalue='on', offvalue='off', command=switch_event)
switch.pack()

switch_var.set('on')

root.mainloop()