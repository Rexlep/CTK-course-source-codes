import customtkinter as ctk
import os

os.system('cls')

def write_note():
    title = title_entry.get()
    text = textbox.get('1.0', 'end')

    with open(f'files/{title}.txt', 'a+', encoding='utf-8') as file:
        file.write(text)

    print('The note has been saved')

    title_entry.delete(0, 'end')
    textbox.delete('1.0', 'end')


def show_note():
    path = 'files'
    items = os.listdir(path)

    for item in items:
        task_frame = ctk.CTkFrame(task_list_frame, fg_color='transparent')
        task_frame.pack(fill='x', padx=10, pady=2)

        task_label = ctk.CTkLabel(task_frame, text=f'- {item}')
        task_label.pack(side='left', fill='x', expand=True)

        show_button = ctk.CTkButton(task_frame, text='Show Note', command=None)
        show_button.pack(side='right', padx=5)



root = ctk.CTk()
root.geometry('400x600')
root.title('Note book')


title_entry = ctk.CTkEntry(root, placeholder_text='Title', width=350, height=40, corner_radius=10)
title_entry.pack(pady=10)

textbox = ctk.CTkTextbox(root, width=350, height=200, corner_radius=10, border_width=2)
textbox.pack(pady=10)

save_button = ctk.CTkButton(root, text='Save', command=write_note)
save_button.pack(pady=10)

display_notes = ctk.CTkScrollableFrame(root, corner_radius=10, width=350, height=200)
display_notes.pack(pady=10)

task_list_frame = display_notes

show_note()

root.mainloop()