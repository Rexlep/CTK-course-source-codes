import customtkinter as ctk

root = ctk.CTk()
root.geometry('400x400')

root.columnconfigure(0, weight=1)
root.rowconfigure(0, weight=1)


btn2 = ctk.CTkButton(root, text='test2')
btn2.grid(sticky='e')

root.mainloop()