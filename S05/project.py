import customtkinter as ctk

def add_number():
    n1 = float(entry_num1.get())
    n2 = float(entry_num2.get())

    result_label.configure(text=f'{n1 + n2}')


def convert_temp():
    c = float(entry_celsuis.get())
    f = (c * 1.8) + 32

    temp_result.configure(text=f'{c} C = {f:.1f} F')


root = ctk.CTk()
root.title('Tabs Project')
root.geometry('400x300')

tabview = ctk.CTkTabview(root, width=380, height=280, corner_radius=15)
tabview.pack(padx=10, pady=10, fill='both', expand=True)

tab1 = tabview.add('Calculator')
tab2 = tabview.add('Temperature')
tab3 = tabview.add('About us')

# -------------------------- Calculator widgets

entry_num1 = ctk.CTkEntry(tab1, placeholder_text='First number')
entry_num1.pack(pady=5)

entry_num2 = ctk.CTkEntry(tab1, placeholder_text='Second number')
entry_num2.pack(pady=5)

add_btn = ctk.CTkButton(tab1, text='Add', command=add_number)
add_btn.pack(pady=5)

result_label = ctk.CTkLabel(tab1, text='Result')
result_label.pack(pady=5)

# -------------------------- Tempretaure widgets

entry_celsuis = ctk.CTkEntry(tab2, placeholder_text='Enter temperature c')
entry_celsuis.pack(pady=5)

convert_button = ctk.CTkButton(tab2, text='Convert', command=convert_temp)
convert_button.pack(pady=5)

temp_result = ctk.CTkLabel(tab2, text='Result')
temp_result.pack(pady=5)

# -------------------------- About us widgets

about_label = ctk.CTkLabel(tab3, text='Simple app\nwith calculator and temp converter\ni hope you enjoy', justify='center')
about_label.pack(expand=True)

root.mainloop()