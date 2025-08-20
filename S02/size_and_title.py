import customtkinter as ctk

root = ctk.CTk()
root.geometry('800x600')
root.title('This is test')
root.attributes('-fullscreen', True)


# ctk.deactivate_automatic_dpi_awareness()

# ctk.set_widget_scaling() you can change the size of widgets with this
# ctk.set_window_scaling(1.1) you can scale the size of the window

btn = ctk.CTkButton(root, text='This is test').pack()

root.mainloop()