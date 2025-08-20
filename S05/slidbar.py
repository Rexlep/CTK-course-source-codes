import customtkinter as ctk

root = ctk.CTk()
root.geometry('600x700')

slide_bar = ctk.CTkFrame(root, width=120, corner_radius=0)
slide_bar.pack(side='left')

btn_home = ctk.CTkButton(slide_bar, text='Home')
btn_home.pack(pady=10, padx=10)

btn_setting = ctk.CTkButton(slide_bar, text='Setting')
btn_setting.pack(pady=10, padx=10)

btn_about = ctk.CTkButton(slide_bar, text='About')
btn_about.pack(pady=10, padx=10)

main_are = ctk.CTkFrame(root)
main_are.pack(side='right', expand=True, fill='both')

root.mainloop()