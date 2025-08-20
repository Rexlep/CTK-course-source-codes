import customtkinter as ctk

root = ctk.CTk()
root.geometry('400x400')

btn = ctk.CTkButton(root, text='test')
btn.pack(side='left', expand=False, pady=10, padx=30)

btn2 = ctk.CTkButton(root, text='test2')
btn2.pack(side='right', expand=False, pady=10, padx=10)


root.mainloop()