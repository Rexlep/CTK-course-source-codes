import customtkinter as ctk

root = ctk.CTk()
root.geometry('600x500')

frame = ctk.CTkFrame(master=root, corner_radius=20)
frame.pack()

btn = ctk.CTkButton(root, text='Test').pack()

root.mainloop()