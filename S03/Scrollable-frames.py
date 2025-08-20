import customtkinter as ctk

root = ctk.CTk()
root.geometry('600x500')

counter = 0

scroolable_frame = ctk.CTkScrollableFrame(root, width=300, height=200, scrollbar_button_color='red', scrollbar_button_hover_color='green')
scroolable_frame.pack()

for i in range(20):
    counter += 1
    label = ctk.CTkLabel(scroolable_frame, text=f'Test {counter}')
    label.pack()


button = ctk.CTkButton(scroolable_frame, text='test')
button.pack()

root.mainloop()