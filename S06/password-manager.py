import customtkinter as ctk

def save_password():
    account = account_entry.get()
    password = password_entry.get()

    if account and password:
        with open('password.txt', 'a+') as file:
            file.write(f'{account}-{password}\n')

        password_entry.delete(0, 'end')
        account_entry.delete(0, 'end')

        status_label.configure(text='Password saved ✅')
    else:
        status_label.configure(text='Please fill the inputs')

def show_button():
    text_box.delete('1.0', 'end')

    try:
        with open('password.txt', 'r') as file:
            text_box.insert('end', file.read())

    except FileExistsError:
        text_box.insert('end', 'No passord saved yet')


def toggle_password():
    if password_entry.cget('show') == '*':
        password_entry.configure(show='')
        toggle_button.configure(text='Hide')

    else:
        password_entry.configure(show='*')
        toggle_button.configure(text='Show')


app = ctk.CTk()
app.title('Passowrd manager')
app.geometry('400x400')

account_entry = ctk.CTkEntry(app, placeholder_text='Account (e.g, Gamil)')
account_entry.pack(pady=10, padx=20, fill='x')

password_entry = ctk.CTkEntry(app, placeholder_text='Password', show='*')
password_entry.pack(pady=10, padx=20, fill='x')

save_button = ctk.CTkButton(app, text='Save Password', command=save_password)
save_button.pack(pady=5)

show_button = ctk.CTkButton(app, text='Show Password', command=show_button)
show_button.pack(pady=5)

toggle_button = ctk.CTkButton(app, text='Show', command=toggle_password)
toggle_button.pack(pady=5)

status_label = ctk.CTkLabel(app, text='')
status_label.pack(pady=5)

text_box = ctk.CTkTextbox(app, width=350, height=200)
text_box.pack(pady=5)


app.mainloop()