import customtkinter as ctk

# ------------------------- Functions -------------------------

def print_user_name():
    # This part of code gets the user information form text fields
    name = entry.get()

    # This method changes the widget settings
    label.configure(text=name)

    # This part allows you to delete the text you have entered in entry form first charachter to the last 
    # you can chose the last char with ctk.END or 'end'
    entry.delete(0, 'end')



# ------------------------- GUI -------------------------

app = ctk.CTk()
app.geometry('400x300')
app.title('Get name')

label = ctk.CTkLabel(app, text='Wellcome', font=('Arial', 20, 'bold'))
label.pack()

entry = ctk.CTkEntry(app, placeholder_text='Enter your name')
entry.pack()

button = ctk.CTkButton(app, text='Print name', command=print_user_name)
button.pack()


app.mainloop()