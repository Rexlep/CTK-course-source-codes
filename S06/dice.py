import customtkinter as ctk
import random

def roll_dice():
    number = random.randint(1, 6)
    colors = ['red', 'green', 'blue', 'orange', 'purple']

    label.configure(text=str(number), text_color=random.choice(colors))

app = ctk.CTk()
app.title('Virtual dice')
app.geometry('300x250')

title = ctk.CTkLabel(app, text='Click to roll the dice')
title.pack(pady=10)

label = ctk.CTkLabel(app, text='0')
label.pack(pady=10)

btn = ctk.CTkButton(app, text='Roll', command=roll_dice)
btn.pack(pady=10)

app.mainloop()