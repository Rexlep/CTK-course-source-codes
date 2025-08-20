import customtkinter as ctk

# This function allows you to get data from textbox
def get_data_from_user():
    data = textbox.get('1.0', 'end')

    if data.strip() == 'python':
        print('user love python')
        return
    print('No python')


def delete_data_from_textbox():
    """
    This function can delete everything from text box
    """
    textbox.delete('1.0', 'end')
    

root = ctk.CTk()

root.geometry('600x500')

# textbox = ctk.CTkTextbox(root, width=300, height=200, corner_radius=8, border_width=5, border_color=None, activate_scrollbars=True, font=('Arial', 18), 
#                          wrap='none', bg_color='red', fg_color="#F58B8B", text_color="#00FFD9", scrollbar_button_color='blue', scrollbar_button_hover_color="#FF27D0")

textbox = ctk.CTkTextbox(root, width=300, height=200)
textbox.pack()

btn1 = ctk.CTkButton(root, text='get data', command=get_data_from_user)
btn1.pack()

btn2 = ctk.CTkButton(root, text='delete data', command=delete_data_from_textbox)
btn2.pack()

textbox.insert('1.0', 'This is test form maktab khooneh')

root.mainloop()