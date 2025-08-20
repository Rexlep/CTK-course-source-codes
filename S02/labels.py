import customtkinter as ctk

root = ctk.CTk()
root.geometry('600x500')

label = ctk.CTkLabel(root, text='This is ctk course', font=('Arial', 18, 'bold'), text_color="#FF0000",
                    fg_color="#CCAAAA", corner_radius=0, width=200, height=100).pack()

root.mainloop()