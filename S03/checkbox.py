import customtkinter as ctk

root = ctk.CTk()
root.geometry('600x500')

def check_box_event():
    print('Value; ', check_var.get())

check_var = ctk.StringVar(value='off')
check_box = ctk.CTkCheckBox(root, text='This is test', variable=check_var, offvalue='off', onvalue='on', command=check_box_event)

check_var.set('on')
check_box.pack()

root.mainloop()

