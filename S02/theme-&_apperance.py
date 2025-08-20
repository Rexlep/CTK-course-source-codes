import customtkinter as ctk

root = ctk.CTk()

ctk.set_appearance_mode('dark')
ctk.set_default_color_theme('green')

button = ctk.CTkButton(root, text='This is test', fg_color="#444444", hover_color="#313131", font=('Shabnam', 18),
                       width=200, height=100, corner_radius=0, border_width=5, state='disable', hover=False,text_color_disabled='')
button.pack()

root.mainloop()