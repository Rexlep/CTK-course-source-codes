import customtkinter as ctk

app = ctk.CTk()
app.geometry('800x500')

entry = ctk.CTkEntry(master=app, placeholder_text='Email', placeholder_text_color="#757575",
                      width=200, height=70, show="*", font=('Shabnam', 14), corner_radius=30, justify='right').pack()


app.mainloop()