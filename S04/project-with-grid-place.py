import customtkinter as ctk

root = ctk.CTk()
root.geometry('400x600')
root.title('Note book')

# root.grid_columnconfigure(0, weight=1)


# title_entry = ctk.CTkEntry(root, placeholder_text='Title', width=350, height=40, corner_radius=10)
# title_entry.grid(row=0, column=0, pady=10)

# textbox = ctk.CTkTextbox(root, width=350, height=200, corner_radius=10, border_width=2)
# textbox.grid(row=1, column=0, pady=10)

# save_button = ctk.CTkButton(root, text='Save', command=None)
# save_button.grid(row=2, column=0, pady=10)

# display_notes = ctk.CTkScrollableFrame(root, corner_radius=10, width=350, height=200)
# display_notes.grid(row=3, column=0, pady=10)

# task_list_frame = display_notes

import customtkinter as ctk

root = ctk.CTk()
root.geometry('400x600')
root.title('Note book')

root.grid_columnconfigure(0, weight=1)


title_entry = ctk.CTkEntry(root, placeholder_text='Title', width=350, height=40, corner_radius=10)
title_entry.place(relx=0.5, y=10, anchor='n')

textbox = ctk.CTkTextbox(root, width=350, height=200, corner_radius=10, border_width=2)
textbox.place(relx=0.5, y=70, anchor='n')

save_button = ctk.CTkButton(root, text='Save', command=None)
save_button.place(relx=0.5, y=290, anchor='n')

display_notes = ctk.CTkScrollableFrame(root, corner_radius=10, width=350, height=200)
display_notes.place(relx=0.5, y=350, anchor='n')


root.mainloop()